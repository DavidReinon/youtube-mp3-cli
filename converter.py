import os
import shutil
from pathlib import Path
from typing import Optional

SUPPORTED_QUALITIES = (192, 256, 320)


class FfmpegNotFoundError(RuntimeError):
    pass


def validate_quality(quality: int) -> int:
    if quality not in SUPPORTED_QUALITIES:
        raise ValueError(
            f"Unsupported quality '{quality}'. Choose one of: {', '.join(map(str, SUPPORTED_QUALITIES))}."
        )
    return quality


def ensure_ffmpeg_available() -> None:
    if shutil.which("ffmpeg") is not None:
        return

    # Fallback for Windows winget installs when PATH is not refreshed yet.
    links_dir = Path.home() / "AppData" / "Local" / "Microsoft" / "WinGet" / "Links"
    if (links_dir / "ffmpeg.exe").exists():
        os.environ["PATH"] = f"{links_dir}{os.pathsep}{os.environ.get('PATH', '')}"
        if shutil.which("ffmpeg") is not None:
            return

    packages_dir = Path.home() / "AppData" / "Local" / "Microsoft" / "WinGet" / "Packages"
    if packages_dir.exists():
        for pkg_dir in sorted(packages_dir.glob("Gyan.FFmpeg.Essentials_*"), reverse=True):
            candidates = [
                p for p in pkg_dir.rglob("ffmpeg.exe") if p.is_file() and "bin" in p.parts
            ]
            if candidates:
                bin_dir = candidates[0].parent
                os.environ["PATH"] = f"{bin_dir}{os.pathsep}{os.environ.get('PATH', '')}"
                if shutil.which("ffmpeg") is not None:
                    return

    raise FfmpegNotFoundError(
        "ffmpeg was not found in PATH. Install ffmpeg and reopen the terminal."
    )


def resolve_output_dir(output: Optional[str]) -> Path:
    if output:
        target = Path(output).expanduser().resolve()
    else:
        target = (Path.home() / "Music" / "YouTube-MP3").resolve()

    target.mkdir(parents=True, exist_ok=True)
    return target
