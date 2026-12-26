"""Fail when required support files, schemas, or local Markdown links are absent."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REQUIRED_FILES = (
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    "README.md",
    "docs/AI_RULES.md",
    "docs/REPO_MAP.md",
    "docs/STATE.md",
    "scripts/script-template.md",
    "scripts/sample-30s.md",
    "storyboards/README.md",
    "storyboards/sample-30s.json",
    "pipeline/__init__.py",
    "pipeline/trim_silence.py",
    "pipeline/format_vertical.py",
    "pipeline/burn_captions.py",
    "schemas/storyboard.schema.json",
    "schemas/caption_timing.schema.json",
    "tests/fixtures/captions.srt",
    "tests/fixtures/captions.json",
    "tests/smoke_test.py",
    ".gitignore",
    ".env.example",
    "requirements.txt",
    "CHANGELOG.md",
)
MARKDOWN_LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def main() -> int:
    errors: list[str] = []
    for relative in (*REQUIRED_FILES, "verify_repo.py"):
        if not (ROOT / relative).is_file():
            errors.append(f"Missing required file: {relative}")

    for markdown in ROOT.rglob("*.md"):
        if any(part in {".git", ".venv"} for part in markdown.parts):
            continue
        for target in MARKDOWN_LINK.findall(markdown.read_text(encoding="utf-8")):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            local_target = target.split("#", 1)[0]
            if not local_target:
                continue
            resolved = (markdown.parent / local_target).resolve()
            if not resolved.exists():
                errors.append(f"Broken local link in {markdown.relative_to(ROOT)}: {target}")

    if errors:
        print("Repository verification failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print(f"Repository verification passed ({len(REQUIRED_FILES) + 1} required files present; local Markdown links resolve).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
