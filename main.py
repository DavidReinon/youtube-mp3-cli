import argparse
import sys

from converter import FfmpegNotFoundError, resolve_output_dir, validate_quality
from downloader import DownloadError, download_youtube_to_mp3


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ytmp3",
        description=(
            "Simple terminal app to download YouTube audio as MP3. "
            "Use only free-to-use content and personal files."
        ),
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    download_parser = subparsers.add_parser("download", help="Download one YouTube URL to MP3")
    download_parser.add_argument("url", help="YouTube URL (youtube.com or youtu.be)")
    download_parser.add_argument(
        "--quality",
        type=int,
        default=192,
        help="MP3 bitrate in kbps: 192 (default), 256, 320",
    )
    download_parser.add_argument(
        "--output",
        type=str,
        default=None,
        help="Output folder path (default: ~/Music/YouTube-MP3)",
    )

    return parser


def run() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "download":
        try:
            quality = validate_quality(args.quality)
            output_dir = resolve_output_dir(args.output)

            print(f"[INFO] Downloading URL: {args.url}")
            print(f"[INFO] Quality: {quality} kbps")
            print(f"[INFO] Output dir: {output_dir}")

            final_path = download_youtube_to_mp3(args.url, output_dir, quality)
            print(f"[OK] Saved MP3: {final_path}")
            return 0
        except ValueError as exc:
            print(f"[ERROR] {exc}", file=sys.stderr)
            return 2
        except FfmpegNotFoundError as exc:
            print(f"[ERROR] {exc}", file=sys.stderr)
            print("[HINT] Download ffmpeg and add it to PATH.", file=sys.stderr)
            return 3
        except DownloadError as exc:
            print(f"[ERROR] {exc}", file=sys.stderr)
            return 4
        except KeyboardInterrupt:
            print("[INFO] Cancelled by user.", file=sys.stderr)
            return 130

    print("[ERROR] Unknown command", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(run())
