# Spelling Bee Lab

A standalone spelling practice site for Grades 2-4, published with GitHub Pages.

`index.html` was originally imported from the Dropbox root on 2026-12-03.
Styles, app scripts, illustrations, and word lists are included in that file.
The site plays American English MP3 clips from `audio/`, with browser speech
synthesis as a fallback. The practice settings can
restrict questions to words the visitor has not attempted. An answer or reveal
marks a word as attempted; listening alone does not. Attempted and missed words
are stored only in the visitor's browser using localStorage. Older review lists
are preserved and count as attempted; previously correct answers were not stored.

After attempting all 150 words in a pass, the visitor can start another pass.
Completed passes retain their word IDs, completion date when known, and counts of
incorrect answers per word. New passes reset attempted words and mistake counts,
but keep the review list. Revealing an answer counts as an attempt, not an
incorrect submission. Counts start with this version and are partial for a pass
that already had progress before the update.

The practice report shows progress and mistake counts from the current browser
as plain text. Where supported, visitors can open their device's share sheet
with the full report. They can also copy or manually select it, or download a
UTF-8 text file. The QR button displays a snapshot another device can open with
its camera, without a messaging app or account. Long reports may show only
per-round totals in the QR snapshot; TXT always includes the full report.
The snapshot stays in the URL fragment and does not upload or sync practice
data. Anyone with the QR or snapshot URL can read it.

`vendor/qrcode.js` is the browser build of
[QR Code Generator 2.0.4](https://github.com/kazuhikoarase/qrcode-generator),
licensed under MIT.

This repository is separate from the NUJRA website. It does not use a custom domain.

## Updates

Update `index.html` on the `main` branch to update the published site.
GitHub Pages serves the repository root.

## Pronunciation audio

Most clips were generated with the American English `af_heart` voice from
[Kokoro v1.0](https://huggingface.co/hexgrad/Kokoro-82M), an Apache-2.0 model.
The model is not included in the site or loaded on visitors' devices.
To regenerate the synthetic clips, install `kokoro-onnx==0.6.1` in a virtual environment
and make `ffmpeg` available. Download `kokoro-v1.0.onnx` and
`voices-v1.0.bin` from the
[model-files-v1.0 release](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0)
into a separate directory. Put `us_gold.json` and `us_silver.json` from the
[Misaki lexicons](https://github.com/hexgrad/misaki/tree/fba1236595f2d2bf21d414ba6e57d25256afada3/misaki/data)
in the same directory, then run
`python tools/generate_pronunciation.py <model_dir>`.

The following human recordings were converted to MP3 from their originals:

- `carve`: [En-us-carve.ogg](https://commons.wikimedia.org/wiki/File:En-us-carve.ogg)
  by [BirdHopper](https://commons.wikimedia.org/wiki/User:BirdHopper),
  [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
- `barge`: [barge (Lingua Libre)](https://commons.wikimedia.org/wiki/File:LL-Q1860_(eng)-Naomi_Persephone_Amethyst_(NaomiAmethyst)-barge.wav)
  spoken and recorded by Naomi Persephone Amethyst (NaomiAmethyst),
  [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
- `foolish`: [En-us-foolish.ogg](https://commons.wikimedia.org/wiki/File:En-us-foolish.ogg)
  by [Dvortygirl](https://commons.wikimedia.org/wiki/User:Dvortygirl),
  [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).
