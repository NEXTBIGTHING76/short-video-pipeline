# Project state

## Supported

- Python 3.10+ command-line tools calling FFmpeg without a shell.
- Silence removal via FFmpeg's `silenceremove` audio filter.
- Center-cropped, square-pixel, H.264/AAC portrait MP4 output at 1080x1920.
- SRT caption rendering through FFmpeg's `subtitles` filter (libass required).
- JSON schema checks and CLI interface smoke tests without sample video.

## Deliberate limits

- No media download, AI generation, transcription, automatic music licensing, or publishing integrations.
- Silence removal is a filter-based edit; review timing and sync on the resulting file.
- Vertical formatting center-crops. Reframe manually if the subject is not centered; there is no face tracking.
- Burned captions use FFmpeg/libass styling defaults. Review readability and platform safe areas.
- No guarantee of current platform duration, codec, or caption requirements; check platform guidance before release.

## Stage contract

The script is the source for spoken wording and beats. Storyboard shot durations should sum to the 30-second example runtime and follow `schemas/storyboard.schema.json`. `tests/fixtures/captions.json` is the JSON caption contract example; `tests/fixtures/captions.srt` is the input format for caption rendering.
