import re
from pathlib import Path

_INVALID_WINDOWS_CHARS = r'[<>:"/\\|?*\x00-\x1F]'


def sanitize_filename(name: str, max_length: int = 180) -> str:
    """Return a Windows-safe filename stem."""
    clean = re.sub(_INVALID_WINDOWS_CHARS, "_", name)
    clean = re.sub(r"\s+", " ", clean).strip(" .")
    if not clean:
        clean = "audio"
    return clean[:max_length].rstrip(" .")


def ensure_unique_filepath(path: Path) -> Path:
    """If path exists, append ' (n)' before extension."""
    if not path.exists():
        return path

    stem = path.stem
    suffix = path.suffix
    parent = path.parent

    counter = 1
    while True:
        candidate = parent / f"{stem} ({counter}){suffix}"
        if not candidate.exists():
            return candidate
        counter += 1
