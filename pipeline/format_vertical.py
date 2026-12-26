"""Center-crop a source into a 1080x1920 H.264/AAC portrait MP4 with FFmpeg."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Input video file")
    parser.add_argument("output", type=Path, help="Output MP4 file")
    parser.add_argument("--width", type=int, default=1080, help="Output width (default: 1080)")
    parser.add_argument("--height", type=int, default=1920, help="Output height (default: 1920)")
    parser.add_argument("--crf", type=int, default=20, help="H.264 constant-rate-factor quality, 0-51 (default: 20)")
    parser.add_argument("--preset", default="medium", help="libx264 speed/size preset (default: medium)")
    parser.add_argument("--ffmpeg", default="ffmpeg", help="FFmpeg executable (default: ffmpeg)")
    return parser


def run(args: argparse.Namespace) -> None:
    if not args.input.is_file():
        raise FileNotFoundError(f"Input file does not exist: {args.input}")
    if args.width <= 0 or args.height <= 0 or args.width % 2 or args.height % 2:
        raise ValueError("--width and --height must be positive even numbers for yuv420p output")
    if not 0 <= args.crf <= 51:
        raise ValueError("--crf must be between 0 and 51")
    if not shutil.which(args.ffmpeg):
        raise RuntimeError(f"FFmpeg executable not found: {args.ffmpeg}")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    video_filter = (
        f"scale={args.width}:{args.height}:force_original_aspect_ratio=increase,"
        f"crop={args.width}:{args.height},setsar=1"
    )
    command = [
        args.ffmpeg, "-hide_banner", "-y", "-i", str(args.input), "-map", "0:v:0", "-map", "0:a?",
        "-vf", video_filter, "-c:v", "libx264", "-preset", args.preset, "-crf", str(args.crf),
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(args.output),
    ]
    subprocess.run(command, check=True)


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        run(args)
    except (FileNotFoundError, RuntimeError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"format_vertical: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
