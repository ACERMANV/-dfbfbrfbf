# YouTube Playlist Downloader

A powerful and easy-to-use Python tool for downloading YouTube playlists and individual videos. Built with `yt-dlp` for reliable and fast downloads.

## Features

- Download entire YouTube playlists
- Download individual videos
- Audio-only download (MP3 format)
- Multiple quality options (720p, 1080p, 1440p, 2160p, or best)
- Download specific range of videos from a playlist
- Progress tracking
- Custom output directory
- Clean and simple command-line interface

## Prerequisites

- Python 3.6 or higher
- FFmpeg (required for audio conversion and video merging)

### Installing FFmpeg

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install ffmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

**Windows:**
Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH

## Installation

1. Clone this repository or download the script:
```bash
git clone <repository-url>
cd <repository-folder>
```

2. Install required Python packages:
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install yt-dlp
```

## Usage

### Basic Usage

Download an entire playlist:
```bash
python youtube_playlist_downloader.py "https://www.youtube.com/playlist?list=PLxxxxxxxx"
```

Download a single video:
```bash
python youtube_playlist_downloader.py "https://www.youtube.com/watch?v=xxxxxxxx"
```

### Advanced Options

**Download as audio only (MP3):**
```bash
python youtube_playlist_downloader.py "PLAYLIST_URL" --audio
```

**Specify video quality:**
```bash
python youtube_playlist_downloader.py "PLAYLIST_URL" --quality 720p
```

**Custom output directory:**
```bash
python youtube_playlist_downloader.py "PLAYLIST_URL" -o my_videos
```

**Download specific range of videos:**
```bash
# Download videos 5 through 10
python youtube_playlist_downloader.py "PLAYLIST_URL" --start 5 --end 10

# Download from video 5 to the end
python youtube_playlist_downloader.py "PLAYLIST_URL" --start 5
```

**Combine options:**
```bash
python youtube_playlist_downloader.py "PLAYLIST_URL" --audio -o music --start 1 --end 20
```

## Command Line Arguments

| Argument | Short | Description | Default |
|----------|-------|-------------|---------|
| `url` | - | YouTube playlist or video URL (required) | - |
| `--output` | `-o` | Output directory | `downloads` |
| `--audio` | `-a` | Download audio only (MP3 format) | `False` |
| `--quality` | `-q` | Video quality: best, worst, 720p, 1080p, 1440p, 2160p | `best` |
| `--start` | - | Starting video index for playlists | `1` |
| `--end` | - | Ending video index for playlists | All videos |

## Examples

### Download a music playlist as MP3:
```bash
python youtube_playlist_downloader.py "https://www.youtube.com/playlist?list=PLxxxxxxxx" --audio -o Music
```

### Download a tutorial series in 1080p:
```bash
python youtube_playlist_downloader.py "https://www.youtube.com/playlist?list=PLxxxxxxxx" --quality 1080p -o Tutorials
```

### Download first 10 videos of a playlist:
```bash
python youtube_playlist_downloader.py "https://www.youtube.com/playlist?list=PLxxxxxxxx" --end 10
```

### Download a single video in best quality:
```bash
python youtube_playlist_downloader.py "https://www.youtube.com/watch?v=xxxxxxxx"
```

## Output Format

Downloaded files are named using the format:
- **Playlists:** `{playlist_index} - {video_title}.{ext}`
- **Single videos:** `{video_title}.{ext}`

## Troubleshooting

### "yt-dlp is not installed" error
```bash
pip install yt-dlp
```

### "FFmpeg not found" warning
Install FFmpeg using the instructions in the Prerequisites section.

### Slow downloads
Try using a different quality setting or check your internet connection.

### Videos failing to download
- Check that the playlist/video URL is correct and publicly accessible
- Some videos may be region-restricted or require authentication
- Try updating yt-dlp: `pip install --upgrade yt-dlp`

## Notes

- Private or age-restricted videos may require authentication
- Download speeds depend on your internet connection
- Large playlists may take considerable time to download
- Always respect copyright and terms of service when downloading content

## License

This tool is provided as-is for educational and personal use.

## Credits

Built with [yt-dlp](https://github.com/yt-dlp/yt-dlp), a youtube-dl fork with additional features and fixes.
