"""Trim leading, trailing, and qualifying internal silence with FFmpeg."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Input video or audio file")
    parser.add_argument("output", type=Path, help="Output file (container inferred from extension)")
    parser.add_argument("--noise-db", type=float, default=-35.0, help="Silence threshold in dB (default: -35)")
    parser.add_argument("--min-silence", type=float, default=0.5, help="Minimum silence duration to remove in seconds (default: 0.5)")
    parser.add_argument("--keep-silence", type=float, default=0.15, help="Silence retained at each detected boundary in seconds (default: 0.15)")
    parser.add_argument("--ffmpeg", default="ffmpeg", help="FFmpeg executable (default: ffmpeg)")
    return parser


def run(args: argparse.Namespace) -> None:
    if not args.input.is_file():
        raise FileNotFoundError(f"Input file does not exist: {args.input}")
    if args.min_silence <= 0 or args.keep_silence < 0:
        raise ValueError("--min-silence must be positive and --keep-silence cannot be negative")
    if not shutil.which(args.ffmpeg):
        raise RuntimeError(f"FFmpeg executable not found: {args.ffmpeg}")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    audio_filter = (
        f"silenceremove=start_periods=1:start_duration={args.min_silence}:"
        f"start_threshold={args.noise_db}dB:stop_periods=-1:"
        f"stop_duration={args.min_silence}:stop_threshold={args.noise_db}dB:"
        f"stop_silence={args.keep_silence}"
    )
    command = [args.ffmpeg, "-hide_banner", "-y", "-i", str(args.input), "-af", audio_filter, "-c:v", "copy", str(args.output)]
    subprocess.run(command, check=True)


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        run(args)
    except (FileNotFoundError, RuntimeError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"trim_silence: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
