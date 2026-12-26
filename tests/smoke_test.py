"""Small smoke checks; no video fixture or FFmpeg encoding is needed."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from jsonschema import validate

ROOT = Path(__file__).resolve().parents[1]


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def check_schema(instance_path: Path, schema_path: Path) -> None:
    validate(instance=load_json(instance_path), schema=load_json(schema_path))


def check_cli(script: str, required_options: tuple[str, ...]) -> None:
    result = subprocess.run(
        [sys.executable, str(ROOT / "pipeline" / script), "--help"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    for option in required_options:
        if option not in result.stdout:
            raise AssertionError(f"{script} help does not document {option}")


def main() -> int:
    check_schema(ROOT / "storyboards" / "sample-30s.json", ROOT / "schemas" / "storyboard.schema.json")
    check_schema(ROOT / "tests" / "fixtures" / "captions.json", ROOT / "schemas" / "caption_timing.schema.json")
    check_cli("trim_silence.py", ("--noise-db", "--min-silence", "--ffmpeg"))
    check_cli("format_vertical.py", ("--width", "--height", "--crf", "--ffmpeg"))
    check_cli("burn_captions.py", ("--font-size", "--margin-v", "--ffmpeg"))
    if not (ROOT / "tests" / "fixtures" / "captions.srt").is_file():
        raise AssertionError("SRT fixture is missing")
    print("Smoke checks passed: schemas, SRT fixture, and CLI help.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (AssertionError, json.JSONDecodeError, OSError, subprocess.CalledProcessError, ValueError) as exc:
        print(f"smoke_test: {exc}", file=sys.stderr)
        raise SystemExit(1)
