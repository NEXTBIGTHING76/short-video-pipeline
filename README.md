# Short Video Pipeline

A model-agnostic, staged toolkit for producing vertical 1080x1920 videos for YouTube Shorts, Instagram Reels, and TikTok. Script, storyboard, and Python/FFmpeg production work are separated so a free-tier chat only needs the one stage being edited.

## Repository stages

1. **Script** — write a retention-structured voiceover in `scripts/`; treat `scripts/script-template.md` as the format reference.
2. **Storyboard** — translate approved script beats into `storyboards/` JSON; validate against `schemas/storyboard.schema.json`.
3. **Production** — run the focused Python CLI tools in `pipeline/`. The scripts invoke FFmpeg and do not require video generation APIs or a large sample video.

See [`docs/REPO_MAP.md`](docs/REPO_MAP.md) for the map and [`docs/STATE.md`](docs/STATE.md) for supported behavior and current limitations.

## Requirements

- Python 3.10 or newer.
- FFmpeg with `ffmpeg` and `ffprobe` available on `PATH`.
- Python packages listed in `requirements.txt`.
- Input media you own or are licensed to use. The pipeline does not fetch media.

### Windows

1. Install Python from python.org and enable the option to add Python to `PATH`.
2. Install FFmpeg using a trusted Windows package manager (for example, `winget install Gyan.FFmpeg`) or the official FFmpeg download links. Add the FFmpeg `bin` directory to `PATH`.
3. Open PowerShell at the repository root and run:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   python verify_repo.py
   python tests/smoke_test.py
   ```

   If PowerShell blocks activation, use `\.venv\Scripts\python.exe` directly rather than changing system-wide execution policy.

### macOS

1. Install Python 3.10+ and FFmpeg, for example with Homebrew: `brew install python ffmpeg`.
2. From the repository root run:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   python verify_repo.py
   python tests/smoke_test.py
   ```

### Linux

1. Install Python 3.10+ and FFmpeg with your distribution package manager (for Debian/Ubuntu: `sudo apt install python3 python3-venv ffmpeg`).
2. From the repository root run:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   python verify_repo.py
   python tests/smoke_test.py
   ```

## Free-tier, stage-focused AI workflow

Use any chat model; keep each request narrow and provide only the stage files it needs. Do not paste the entire repository into a chat.

- **Claude — retention and pacing audits:** provide `docs/AI_RULES.md`, `scripts/script-template.md`, and the script under review. Ask for a timestamped hook/payoff/pacing audit and specific edits, preserving the target runtime.
- **Gemini — long reference notes:** provide `docs/AI_RULES.md` and only the reference notes needed for a script or storyboard. Ask for a concise, sourced fact brief or beat mapping; distinguish verified facts from creative suggestions.
- **ChatGPT — quick CLI/regex fixes:** provide `docs/AI_RULES.md` and the one relevant `pipeline/*.py` file, command, or error. Ask for a minimal fix and a short local test; do not include scripts or storyboard files unless needed.

An AI suggestion is not a fact check, license, or substitute for testing. Keep scripts, shot lists, and automation changes in their own directories and verify the repo after edits.

## CLI quick start

```sh
python pipeline/trim_silence.py input.mp4 output.trimmed.mp4 --noise-db -35 --min-silence 0.5
python pipeline/format_vertical.py input.trimmed.mp4 output.vertical.mp4
python pipeline/burn_captions.py output.vertical.mp4 tests/fixtures/captions.srt output.captioned.mp4
```

Each command has `--help`. `burn_captions.py` uses FFmpeg's subtitles filter, which requires an FFmpeg build with libass. Caption paths containing special filter characters are escaped by the tool. Review output and rights before publishing; platform specifications and safe areas can change.

## Validation

```sh
python verify_repo.py
python tests/smoke_test.py
```

The smoke test validates the included storyboard and caption JSON against their schemas and checks all three CLIs' help/required options. It does not need a large video file or run FFmpeg encoding.
