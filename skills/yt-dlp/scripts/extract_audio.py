#!/usr/bin/env python3
"""
Extract audio from video using yt-dlp and ffmpeg.
"""

import sys
import os
import argparse

import yt_dlp


def extract_audio(url, output_dir=None, format='mp3', quality='192', playlist=False, write_metadata=False):
    """Extract audio from video."""
    if output_dir is None:
        output_dir = os.getcwd()

    ydl_opts = {
        'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
        'format': 'bestaudio[ext=m4a]/bestaudio',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': format,
            'preferredquality': quality,
        }],
        'noplaylist': not playlist,
        'writeinfojson': write_metadata,
        'writethumbnail': write_metadata,
    }

    print(f"Extracting audio from: {url}", file=sys.stderr)
    print(f"Output format: {format}", file=sys.stderr)
    print(f"Output directory: {output_dir}", file=sys.stderr)

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            retcode = ydl.download([url])
            return retcode == 0
    except Exception as e:
        print(f"Audio extraction failed: {e}", file=sys.stderr)
        return False


def main():
    parser = argparse.ArgumentParser(description='Extract audio from video using yt-dlp')
    parser.add_argument('url', help='Video URL')
    parser.add_argument('-o', '--output', help='Output directory', default=os.getcwd())
    parser.add_argument('-f', '--format', help='Audio format', default='mp3',
                        choices=['mp3', 'm4a', 'opus', 'flac', 'wav'])
    parser.add_argument('-q', '--quality', help='Audio quality', default='192')
    parser.add_argument('--playlist', action='store_true',
                        help='Extract audio for entire playlist when URL points to a playlist')
    parser.add_argument('--write-metadata', action='store_true',
                        help='Also write .info.json metadata and thumbnail files')
    args = parser.parse_args()

    success = extract_audio(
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
