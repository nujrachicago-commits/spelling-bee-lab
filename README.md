# Spelling Bee Lab

A standalone spelling practice site for Grades 2-4, published with GitHub Pages.

`index.html` was originally imported from the Dropbox root on 2026-12-03.
All styles, scripts, illustrations, and word lists are included in that file.
The site plays American English MP3 clips from `audio/`, with browser speech
synthesis as a fallback. The practice settings can
restrict questions to words the visitor has not attempted. An answer or reveal
marks a word as attempted; listening alone does not. Attempted and missed words
are stored only in the visitor's browser using localStorage. Older review lists
are preserved and count as attempted; previously correct answers were not stored.

This repository is separate from the NUJRA website. It does not use a custom domain.

## Updates

Update `index.html` on the `main` branch to update the published site.
GitHub Pages serves the repository root.

## Pronunciation audio

The clips were generated with the American English `af_heart` voice from
[Kokoro v1.0](https://huggingface.co/hexgrad/Kokoro-82M), an Apache-2.0 model.
The model is not included in the site or loaded on visitors' devices.
To regenerate the clips, install `kokoro-onnx==0.6.1` in a virtual environment
and make `ffmpeg` available. Download `kokoro-v1.0.onnx` and
`voices-v1.0.bin` from the
[model-files-v1.0 release](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0)
into a separate directory. Put `us_gold.json` and `us_silver.json` from the
[Misaki lexicons](https://github.com/hexgrad/misaki/tree/fba1236595f2d2bf21d414ba6e57d25256afada3/misaki/data)
in the same directory, then run
`python tools/generate_pronunciation.py <model_dir>`.
