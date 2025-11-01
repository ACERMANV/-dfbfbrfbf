#!/usr/bin/env python3
"""
YouTube Playlist Downloader
A simple and powerful tool to download YouTube playlists
"""

import os
import sys
import argparse
from pathlib import Path
try:
    import yt_dlp
except ImportError:
    print("Error: yt-dlp is not installed. Please run: pip install yt-dlp")
    sys.exit(1)


class PlaylistDownloader:
    """YouTube Playlist Downloader using yt-dlp"""

    def __init__(self, output_dir="downloads", audio_only=False, quality="best"):
        """
        Initialize the downloader

        Args:
            output_dir: Directory to save downloaded files
            audio_only: Download only audio (MP3 format)
            quality: Video quality (best, worst, or specific resolution like 720p)
        """
        self.output_dir = Path(output_dir)
        self.audio_only = audio_only
        self.quality = quality
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def download_playlist(self, playlist_url, start_index=1, end_index=None):
        """
        Download a YouTube playlist

        Args:
            playlist_url: URL of the YouTube playlist
            start_index: Starting video index (1-based)
            end_index: Ending video index (None for all videos)
        """
        print(f"\n{'='*60}")
        print(f"YouTube Playlist Downloader")
        print(f"{'='*60}\n")

        # Configure yt-dlp options
        ydl_opts = {
            'outtmpl': str(self.output_dir / '%(playlist_index)s - %(title)s.%(ext)s'),
            'progress_hooks': [self._progress_hook],
            'quiet': False,
            'no_warnings': False,
        }

        # Set playlist range
        if start_index > 1 or end_index:
            playlist_items = f"{start_index}-{end_index if end_index else '*'}"
            ydl_opts['playlist_items'] = playlist_items

        # Configure format based on user preference
        if self.audio_only:
            ydl_opts['format'] = 'bestaudio/best'
            ydl_opts['postprocessors'] = [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }]
            print("Mode: Audio Only (MP3)")
        else:
            if self.quality == 'best':
                ydl_opts['format'] = 'bestvideo+bestaudio/best'
            elif self.quality == 'worst':
                ydl_opts['format'] = 'worst'
            else:
                # Specific resolution like 720p
                ydl_opts['format'] = f'bestvideo[height<={self.quality[:-1]}]+bestaudio/best[height<={self.quality[:-1]}]'
            ydl_opts['merge_output_format'] = 'mp4'
            print(f"Mode: Video ({self.quality} quality)")

        print(f"Output Directory: {self.output_dir.absolute()}")
        print(f"Playlist URL: {playlist_url}\n")

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                # Extract playlist info
                print("Fetching playlist information...")
                info = ydl.extract_info(playlist_url, download=False)

                if 'entries' in info:
                    total_videos = len(info['entries'])
                    playlist_title = info.get('title', 'Unknown Playlist')

                    print(f"\nPlaylist: {playlist_title}")
                    print(f"Total Videos: {total_videos}")
                    print(f"\nStarting download...\n")

                    # Download the playlist
                    ydl.download([playlist_url])

                    print(f"\n{'='*60}")
                    print("Download completed successfully!")
                    print(f"{'='*60}\n")
                else:
                    print("Error: No videos found in the playlist")

        except Exception as e:
            print(f"\nError occurred: {str(e)}")
            sys.exit(1)

    def download_single_video(self, video_url):
        """
        Download a single YouTube video

        Args:
            video_url: URL of the YouTube video
        """
        print(f"\n{'='*60}")
        print(f"YouTube Video Downloader")
        print(f"{'='*60}\n")

        # Configure yt-dlp options
        ydl_opts = {
            'outtmpl': str(self.output_dir / '%(title)s.%(ext)s'),
            'progress_hooks': [self._progress_hook],
            'quiet': False,
            'no_warnings': False,
        }

        # Configure format based on user preference
        if self.audio_only:
            ydl_opts['format'] = 'bestaudio/best'
            ydl_opts['postprocessors'] = [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }]
            print("Mode: Audio Only (MP3)")
        else:
            if self.quality == 'best':
                ydl_opts['format'] = 'bestvideo+bestaudio/best'
            else:
                ydl_opts['format'] = f'bestvideo[height<={self.quality[:-1]}]+bestaudio/best[height<={self.quality[:-1]}]'
            ydl_opts['merge_output_format'] = 'mp4'
            print(f"Mode: Video ({self.quality} quality)")

        print(f"Output Directory: {self.output_dir.absolute()}")
        print(f"Video URL: {video_url}\n")

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                print("Downloading video...")
                ydl.download([video_url])

                print(f"\n{'='*60}")
                print("Download completed successfully!")
                print(f"{'='*60}\n")

        except Exception as e:
            print(f"\nError occurred: {str(e)}")
            sys.exit(1)

    def _progress_hook(self, d):
        """Progress hook for yt-dlp"""
        if d['status'] == 'downloading':
            if 'total_bytes' in d:
                percent = d['downloaded_bytes'] / d['total_bytes'] * 100
                print(f"\rDownloading: {percent:.1f}% "
                      f"({d['downloaded_bytes'] / 1024 / 1024:.1f}MB / "
                      f"{d['total_bytes'] / 1024 / 1024:.1f}MB)", end='')
            elif 'downloaded_bytes' in d:
                print(f"\rDownloading: {d['downloaded_bytes'] / 1024 / 1024:.1f}MB", end='')
        elif d['status'] == 'finished':
            print(f"\nDownload finished, processing...")


def main():
    """Main function to handle command line arguments"""
    parser = argparse.ArgumentParser(
        description='Download YouTube playlists and videos',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Download entire playlist
  %(prog)s https://www.youtube.com/playlist?list=PLxxxxxxxx

  # Download playlist as audio only (MP3)
  %(prog)s https://www.youtube.com/playlist?list=PLxxxxxxxx --audio

  # Download playlist with specific quality
  %(prog)s https://www.youtube.com/playlist?list=PLxxxxxxxx --quality 720p

  # Download playlist to custom directory
  %(prog)s https://www.youtube.com/playlist?list=PLxxxxxxxx -o my_videos

  # Download specific range of videos from playlist
  %(prog)s https://www.youtube.com/playlist?list=PLxxxxxxxx --start 5 --end 10

  # Download single video
  %(prog)s https://www.youtube.com/watch?v=xxxxxxxx
        """
    )

    parser.add_argument(
        'url',
        help='YouTube playlist or video URL'
    )

    parser.add_argument(
        '-o', '--output',
        default='downloads',
        help='Output directory (default: downloads)'
    )

    parser.add_argument(
        '-a', '--audio',
        action='store_true',
        help='Download audio only (MP3 format)'
    )

    parser.add_argument(
        '-q', '--quality',
        default='best',
        choices=['best', 'worst', '720p', '1080p', '1440p', '2160p'],
        help='Video quality (default: best)'
    )

    parser.add_argument(
        '--start',
        type=int,
        default=1,
        help='Starting video index for playlists (default: 1)'
    )

    parser.add_argument(
        '--end',
        type=int,
        default=None,
        help='Ending video index for playlists (default: all)'
    )

    args = parser.parse_args()

    # Create downloader instance
    downloader = PlaylistDownloader(
        output_dir=args.output,
        audio_only=args.audio,
        quality=args.quality
    )

    # Determine if URL is a playlist or single video
    if 'playlist' in args.url or 'list=' in args.url:
        downloader.download_playlist(args.url, args.start, args.end)
    else:
        downloader.download_single_video(args.url)


if __name__ == '__main__':
    main()
