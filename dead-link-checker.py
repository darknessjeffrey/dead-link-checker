#!/usr/bin/env python3
# Made by Lucifer
# Telegram: @LuciferXFighter
"""dead-link-checker: find broken links inside a Markdown file.

Problem: a document or README links to pages that moved or disappeared,
and you only find out when a reader clicks one.
"""

import argparse
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

LINK_RE = re.compile(r"\[[^\]]*\]\((https?://[^)\s]+)\)")


def check(entry):
    line_no, url = entry
    request = urllib.request.Request(
        url, method="HEAD",
        headers={"User-Agent": "dead-link-checker/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            return line_no, url, response.status
    except urllib.error.HTTPError as exc:
        return line_no, url, exc.code
    except Exception as exc:
        return line_no, url, f"ERROR: {exc}"


def main():
    parser = argparse.ArgumentParser(
        description="Check links in a Markdown file for dead ones.")
    parser.add_argument("file", help="Markdown file to check")
    parser.add_argument("--workers", type=int, default=10,
                        help="parallel checks (default: 10)")
    args = parser.parse_args()

    try:
        with open(args.file, encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"Error: file not found: {args.file}", file=sys.stderr)
        return 1

    links = []
    for number, line in enumerate(lines, start=1):
        for url in LINK_RE.findall(line):
            links.append((number, url))
    if not links:
        print("No links found in the file.")
        return 0

    print(f"Checking {len(links)} link(s) ...")
    dead = 0
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for line_no, url, status in pool.map(check, links):
            ok = isinstance(status, int) and status < 400
            if not ok:
                dead += 1
                print(f"  line {line_no}: [{status}] {url}")
    print()
    if dead:
        print(f"{dead} dead link(s) out of {len(links)}.")
        return 1
    print(f"All {len(links)} link(s) are alive.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
