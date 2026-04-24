# ytmp3 - YouTube to MP3 CLI

Simple terminal app to download one YouTube URL as MP3.

Important:
- Use only free-to-use content (royalty-free, CC, or your own files).
- This tool is for personal use.
- You are responsible for content rights and platform terms.

## Requirements

- Python 3.10+
- ffmpeg available in PATH

## Install

```bash
cd youtube-mp3-cli
py -m pip install -r requirements.txt
```

## Usage

```bash
python main.py download "https://www.youtube.com/watch?v=VIDEO_ID"
```

Quality options:

```bash
python main.py download "https://www.youtube.com/watch?v=VIDEO_ID" --quality 192
python main.py download "https://www.youtube.com/watch?v=VIDEO_ID" --quality 256
python main.py download "https://www.youtube.com/watch?v=VIDEO_ID" --quality 320
```

Custom output folder:

```bash
python main.py download "https://www.youtube.com/watch?v=VIDEO_ID" --output "C:\\Users\\David\\Music\\TyBeats"
```

Defaults:
- `--quality`: `192`
- `--output`: `~/Music/YouTube-MP3`
- If file exists, app auto-renames to `name (1).mp3`, `name (2).mp3`, etc.

## Troubleshooting

- `ffmpeg was not found in PATH`:
  - Install ffmpeg
  - Reopen terminal
  - Check with: `ffmpeg -version`

- `yt-dlp is not installed`:
  - Run: `pip install -r requirements.txt`

- URL errors:
  - Ensure URL is from `youtube.com` or `youtu.be`

- Warning `No supported JavaScript runtime could be found`:
  - Install Node.js (or Deno) and reopen terminal.
  - Then retry the same command.
