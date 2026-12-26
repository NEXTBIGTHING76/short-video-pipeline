# AI editing rules

## Use only the stage in scope

- **Scripts:** `scripts/` contains spoken-word copy and retention beats. Preserve the template's timing, runtime target, and factual uncertainty.
- **Storyboards:** `storyboards/` contains shot lists, not revised narration. Preserve shot IDs and total runtime; validate JSON using `schemas/storyboard.schema.json`.
- **Pipeline:** `pipeline/` contains Python command-line wrappers around FFmpeg. Keep each CLI focused, report actionable errors to stderr with a nonzero exit status, and do not silently substitute inputs or output.
- **Docs/schemas/tests:** change only when directly required by a stage change. Keep examples and schemas consistent.

## Boundaries and quality

1. Load this file plus only the relevant stage file(s); do not request or rewrite unrelated stages.
2. Do not invent factual claims, citations, footage rights, or successful render results. Mark uncertain claims for human verification in the script.
3. Keep 1080x1920 portrait output, explicit timestamps, readable captions, and safe-area composition in mind.
4. Preserve cross-stage contracts: storyboard fields are defined by `schemas/storyboard.schema.json`; caption fixture shape is defined by `schemas/caption_timing.schema.json`; command options are documented by each CLI's `--help`.
5. Prefer small changes, standard-library Python where practical, FFmpeg argument arrays (never shell command strings), and tests that run without large media.
6. Never add API keys or credentials. `.env.example` is documentation only; secrets and local media are ignored by Git.
7. Before handing off, run `python verify_repo.py` and `python tests/smoke_test.py` when the Python dependencies are installed.

## Model routing examples

- Claude: retention or pacing audit; include the script template and the one script.
- Gemini: digest long source notes; include only the selected notes and target script/storyboard stage.
- ChatGPT: fix a focused CLI, command, or regex issue; include only the relevant pipeline file and error.

Tool choice is optional; repository contracts do not depend on a model or provider.
