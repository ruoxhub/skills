#!/usr/bin/env python3
"""
Extract video URLs from text, files, or stdin.
"""

import sys
import os
import re
import json
from urllib.parse import urlparse

VIDEO_DOMAINS = [
    r'youtube\.com',
    r'youtu\.be',
    r'twitter\.com',
    r'x\.com',
    r'vimeo\.com',
    r'tiktok\.com',
    r'instagram\.com',
    r'facebook\.com',
    r'fb\.watch',
    r'twitch\.tv',
    r'dailymotion\.com',
    r'nicovideo\.jp',
    r'bilibili\.com',
    r'douyin\.com',
    r'reddit\.com',
    r'streamable\.com',
    r'clips\.twitch\.tv',
    r'video\.twimg\.com',
]


def extract_urls_from_text(text):
    """Extract all URLs from text and filter video URLs."""
    url_pattern = r'https?://(?:www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b(?:[-a-zA-Z0-9()@:%_\+.~#?&//=]*)'
    all_urls = re.findall(url_pattern, text, re.IGNORECASE)

    video_urls = []
    for url in all_urls:
        parsed = urlparse(url)
        domain = parsed.netloc.lower()

        if domain.startswith('www.'):
            domain = domain[4:]

        for video_domain in VIDEO_DOMAINS:
            if re.search(video_domain, domain):
                video_urls.append(url)
                break

    return video_urls


def extract_urls_from_file(file_path):
    """Extract URLs from a file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    return extract_urls_from_text(content)


def main():
    if len(sys.argv) < 2:
        if not sys.stdin.isatty():
            content = sys.stdin.read()
            urls = extract_urls_from_text(content)
            print(json.dumps(urls, indent=2))
            return
        print("Usage: extract_urls.py <text_or_file>", file=sys.stderr)
        print("       Or pipe text via stdin: cat file.txt | python3 extract_urls.py", file=sys.stderr)
        sys.exit(1)

    input_arg = sys.argv[1]

    if os.path.isfile(input_arg):
        urls = extract_urls_from_file(input_arg)
    else:
        urls = extract_urls_from_text(input_arg)

    print(json.dumps(urls, indent=2))


if __name__ == '__main__':
    main()
