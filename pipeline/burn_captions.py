"""Burn an SRT subtitle file into video with FFmpeg's libass subtitles filter."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Input video file")
    parser.add_argument("captions", type=Path, help="UTF-8 SRT subtitle file")
    parser.add_argument("output", type=Path, help="Output video file")
    parser.add_argument("--font-size", type=int, default=52, help="Subtitle font size in pixels (default: 52)")
    parser.add_argument("--margin-v", type=int, default=240, help="Vertical safe-area margin in pixels (default: 240)")
    parser.add_argument("--ffmpeg", default="ffmpeg", help="FFmpeg executable (default: ffmpeg)")
    return parser


def escape_subtitle_path(path: Path) -> str:
    """Escape characters significant to FFmpeg's subtitles-filter option parser."""
    value = path.resolve().as_posix()
    for character in ("\\", ":", "'", ",", "[", "]"):
        value = value.replace(character, "\\" + character)
    return value


def run(args: argparse.Namespace) -> None:
    if not args.input.is_file():
        raise FileNotFoundError(f"Input video does not exist: {args.input}")
    if not args.captions.is_file():
        raise FileNotFoundError(f"Caption file does not exist: {args.captions}")
    if args.font_size <= 0 or args.margin_v < 0:
        raise ValueError("--font-size must be positive and --margin-v cannot be negative")
    if not shutil.which(args.ffmpeg):
        raise RuntimeError(f"FFmpeg executable not found: {args.ffmpeg}")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    style = f"FontSize={args.font_size},Outline=2,Shadow=0,MarginV={args.margin_v},Alignment=2"
    subtitle_filter = f"subtitles=filename='{escape_subtitle_path(args.captions)}':force_style='{style}'"
    command = [args.ffmpeg, "-hide_banner", "-y", "-i", str(args.input), "-vf", subtitle_filter, "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-c:a", "copy", "-movflags", "+faststart", str(args.output)]
    subprocess.run(command, check=True)


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        run(args)
    except (FileNotFoundError, RuntimeError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"burn_captions: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
