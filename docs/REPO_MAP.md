# Repository map

| Path | Purpose | Load for |
|---|---|---|
| `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` | Short pointers to the shared AI rules | Any AI-assisted edit |
| `docs/AI_RULES.md` | Single source of truth for stage boundaries and quality rules | Every AI-assisted edit |
| `docs/STATE.md` | Supported behavior, dependencies, and limitations | Pipeline planning |
| `scripts/script-template.md` | Retention-structured timed script format | Writing or auditing scripts |
| `scripts/sample-30s.md` | Complete 30-second example | Script format reference |
| `storyboards/sample-30s.json` | Beat-matched camera, lighting, and audio shot list | Storyboard edits |
| `schemas/storyboard.schema.json` | Canonical JSON contract for storyboard files | Storyboard validation |
| `schemas/caption_timing.schema.json` | Caption cue JSON contract | Caption data validation |
| `pipeline/trim_silence.py` | Remove silence with FFmpeg `silenceremove` | Silence trimming |
| `pipeline/format_vertical.py` | Center-crop and encode 1080x1920 video | Portrait formatting |
| `pipeline/burn_captions.py` | Render SRT captions with FFmpeg/libass | Caption rendering |
| `tests/fixtures/` | Small SRT and JSON caption examples | Smoke tests and format reference |
| `tests/smoke_test.py` | Schema and CLI-interface smoke test; no media encoding | Local verification |
| `verify_repo.py` | Check required files and local Markdown links | Any change touching paths/docs |

## Stage flow

`script-template.md` → approved script → `storyboards/sample-30s.json` format → source footage → `trim_silence.py` → `format_vertical.py` → `burn_captions.py` → human review and publication.

The storyboard schema is canonical; the sample storyboard is a data example, not executable editing instructions. Caption JSON is a validation-friendly timing representation. The current caption-burning CLI accepts SRT directly.
