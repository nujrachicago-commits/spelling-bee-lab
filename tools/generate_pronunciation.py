"""Generate the site's American English MP3s with Kokoro and ffmpeg."""

import argparse
import json
from pathlib import Path
import re
import subprocess

import numpy as np
import onnxruntime as ort
from kokoro_onnx import Kokoro


SITE = Path(__file__).resolve().parents[1]
RECORDED_WORDS = {"barge", "carve", "foolish"}
# Compounds not listed in the Misaki lexicons.
PRONUNCIATION = {
    "footprints": "f\u02c8\u028atp\u0279\u02cc\u026ants",
    "tiptoed": "t\u02c8\u026apt\u02ccOd",
    "wetlands": "w\u02c8\u025btl\u02cc\u00e6ndz",
}


def site_words():
    html = (SITE / "index.html").read_text(encoding="utf-8")
    source = html.split("const WORDS = {", 1)[1].split("\n  };", 1)[0]
    rows = re.findall(r"\s+[234]: `([A-Za-z ]+)`\.split\(' '\)", source)
    if len(rows) != 3:
        raise ValueError("Could not read the three spelling lists from index.html.")
    return list(dict.fromkeys(word.lower() for row in rows for word in row.split()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model_dir", type=Path)
    parser.add_argument("--output", type=Path, default=SITE / "audio")
    parser.add_argument("--word", action="append", default=[])
    args = parser.parse_args()
    candidates = site_words()
    words = [w.lower() for w in args.word] if args.word else candidates
    if any(w not in candidates for w in words):
        parser.error("Word overrides must be in the site's spelling lists.")
    if args.word and RECORDED_WORDS.intersection(words):
        parser.error("Recorded words are maintained separately; see README.md.")
    words = [w for w in words if w not in RECORDED_WORDS]

    options = ort.SessionOptions()
    options.intra_op_num_threads = 2
    inference = ort.InferenceSession(
        str(args.model_dir / "kokoro-v1.0.onnx"),
        sess_options=options,
        providers=["CPUExecutionProvider"],
    )
    kokoro = Kokoro.from_session(inference, str(args.model_dir / "voices-v1.0.bin"))
    lexicon = json.loads((args.model_dir / "us_silver.json").read_text(encoding="utf-8"))
    lexicon.update(json.loads((args.model_dir / "us_gold.json").read_text(encoding="utf-8")))
    sources = {}
    for word in words:
        source = PRONUNCIATION.get(word) or lexicon.get(word) or lexicon.get(word.capitalize())
        if isinstance(source, dict):
            source = source["VERB" if word == "permit" else "DEFAULT"]
        if not source or kokoro.tokenizer.known(source) != source:
            raise ValueError(f"Missing or unsupported pronunciation for {word!r}: {source!r}")
        sources[word] = source

    args.output.mkdir(parents=True, exist_ok=True)
    for word, source in sources.items():
        signal, rate = kokoro.create(
            source, voice="af_heart", speed=0.95, lang="en-us",
            is_phonemes=True,
        )
        peak = np.max(np.abs(signal))
        if not np.isfinite(peak) or peak < 0.01 or len(signal) < rate * 0.12:
            raise ValueError(f"No usable audio for {word!r}")
        signal = np.pad(signal * (0.8 / peak), (int(rate * 0.06), int(rate * 0.15)))
        subprocess.run(
            ["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(rate),
             "-ac", "1", "-i", "pipe:0", "-codec:a", "libmp3lame", "-b:a", "64k",
             str(args.output / f"{word}.mp3")],
            input=signal.astype("<f4").tobytes(),
            check=True,
        )
    print(f"Generated {len(words)} American English MP3 clips.", flush=True)


if __name__ == "__main__":
    main()
