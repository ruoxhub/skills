#!/usr/bin/env python3
"""
Video downloader using yt-dlp.
Supports downloading videos from various platforms.
"""

import sys
import os
import json
import argparse
from urllib.parse import urlparse

import yt_dlp

VALID_DOMAINS = [
    'youtube.com', 'youtu.be', 'twitter.com', 'x.com', 'vimeo.com',
    'tiktok.com', 'instagram.com', 'facebook.com', 'fb.watch',
    'twitch.tv', 'dailymotion.com', 'nicovideo.jp', 'bilibili.com',
    'reddit.com', 'streamable.com', 'clips.twitch.tv', 'video.twimg.com',
    'douyin.com'
]


def is_video_url(url):
    """Check if URL looks like a video URL."""
    try:
        parsed = urlparse(url)
        domain = parsed.netloc.lower()

        if domain.startswith('www.'):
            domain = domain[4:]

        for valid_domain in VALID_DOMAINS:
            if valid_domain in domain:
                return True

        return False
    except Exception:
        return False


def extract_video_info(url):
    """Extract video information using yt-dlp."""
    try:
        ydl_opts = {
            'extract_flat': 'in_playlist',
            'skip_download': True,
            'quiet': True,
            'no_warnings': True,
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return ydl.sanitize_info(info)
    except Exception as e:
        print(f"Error extracting video info: {e}", file=sys.stderr)
        return None


def download_video(url, output_dir=None, format=None, quality=None, playlist=False, write_metadata=False):
    """Download video using yt-dlp."""
    if output_dir is None:
        output_dir = os.getcwd()

    ydl_opts = {
        'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
        'noplaylist': not playlist,
        'writeinfojson': write_metadata,
        'writethumbnail': write_metadata,
    }

    if format:
        ydl_opts['format'] = format
    elif quality:
        quality_map = {
            'best': 'best',
            '1080p': 'bestvideo[height<=1080]+bestaudio/best',
            '720p': 'bestvideo[height<=720]+bestaudio/best',
            '480p': 'bestvideo[height<=480]+bestaudio/best',
            'audio': 'bestaudio'
        }
        if quality in quality_map:
            ydl_opts['format'] = quality_map[quality]

    print(f"Downloading video from: {url}", file=sys.stderr)
    print(f"Output directory: {output_dir}", file=sys.stderr)

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            retcode = ydl.download([url])
            return retcode == 0
    except Exception as e:
        print(f"Download failed: {e}", file=sys.stderr)
        return False


def main():
    parser = argparse.ArgumentParser(description='Download video using yt-dlp')
    parser.add_argument('url', help='Video URL to download')
    parser.add_argument('-o', '--output', help='Output directory', default=os.getcwd())
    parser.add_argument('-f', '--format', help='Video format selector')
    parser.add_argument('-q', '--quality',
                        choices=['best', '1080p', '720p', '480p', 'audio'],
                        help='Video quality')
    parser.add_argument('--playlist', action='store_true',
                        help='Download entire playlist when URL points to a playlist')
    parser.add_argument('--write-metadata', action='store_true',
                        help='Also write .info.json metadata and thumbnail files')
    parser.add_argument('--info-only', action='store_true',
                        help='Only extract video info, do not download')

    args = parser.parse_args()

    if not is_video_url(args.url):
        print(f"Warning: URL does not appear to be from a known video platform: {args.url}", file=sys.stderr)
        print("Will attempt download anyway.", file=sys.stderr)

    if args.info_only:
        info = extract_video_info(args.url)
        if info:
            print(json.dumps(info, indent=2))
            sys.exit(0)
        else:
            sys.exit(1)
    else:
        success = download_video(
            args.url,
            args.output,
            args.format,
            args.quality,
            playlist=args.playlist,
            write_metadata=args.write_metadata,
        )
        sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
