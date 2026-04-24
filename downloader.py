from pathlib import Path
from urllib.parse import urlparse

from converter import ensure_ffmpeg_available
from utils import ensure_unique_filepath, sanitize_filename


class DownloadError(RuntimeError):
    pass


def _validate_youtube_url(url: str) -> None:
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"}:
        raise DownloadError("Invalid URL scheme. Use http:// or https://")

    host = (parsed.netloc or "").lower()
    if "youtube.com" not in host and "youtu.be" not in host:
        raise DownloadError("URL must be from youtube.com or youtu.be")


def download_youtube_to_mp3(url: str, output_dir: Path, quality: int) -> Path:
    """Download one YouTube URL as MP3 and return final path."""
    _validate_youtube_url(url)
    ensure_ffmpeg_available()

    try:
        from yt_dlp import YoutubeDL
        from yt_dlp.utils import DownloadError as YtDlpError
    except Exception as exc:
        raise DownloadError("yt-dlp is not installed. Run: pip install -r requirements.txt") from exc

    # First pass: get title to sanitize and precompute unique final filename.
    info_opts = {
        "quiet": True,
        "no_warnings": True,
        "noplaylist": True,
        "windowsfilenames": True,
    }

    try:
        with YoutubeDL(info_opts) as ydl:
            info = ydl.extract_info(url, download=False)
    except YtDlpError as exc:
        raise DownloadError(f"Could not read video info: {exc}") from exc

    title = info.get("title") or info.get("id") or "audio"
    safe_title = sanitize_filename(title)
    final_mp3 = ensure_unique_filepath(output_dir / f"{safe_title}.mp3")
    outtmpl = str(final_mp3.with_suffix(".%(ext)s"))

    download_opts = {
        "format": "bestaudio/best",
        "outtmpl": outtmpl,
        "noplaylist": True,
        "windowsfilenames": True,
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": str(quality),
            }
        ],
    }

    try:
        with YoutubeDL(download_opts) as ydl:
            ydl.download([url])
    except YtDlpError as exc:
        raise DownloadError(f"Download/conversion failed: {exc}") from exc

    if not final_mp3.exists():
        raise DownloadError("Conversion finished but output MP3 was not found.")

    return final_mp3
