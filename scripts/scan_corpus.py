#!/usr/bin/env python3
"""Scan a content corpus directory and emit a manifest table.

Usage:
    python3 scan_corpus.py <dir> [--ext md,txt] [--json] [--max-preview 100]

Output columns: 文件 | 标题 | 首段预览 | 字数
Sorting: by filename ascending.
"""

import argparse
import json
import os
import re
import sys

DEFAULT_EXTS = {".md", ".markdown", ".txt"}


def read_text(path):
    for enc in ("utf-8", "utf-8-sig", "gb18030"):
        try:
            with open(path, "r", encoding=enc) as f:
                return f.read()
        except UnicodeDecodeError:
            continue
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        return f.read()


def extract_title(text, filename):
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        m = re.match(r"^#{1,6}\s+(.+)$", s)
        if m:
            return m.group(1).strip()
        if s.startswith("---"):
            continue
        return os.path.splitext(os.path.basename(filename))[0]
    return os.path.splitext(os.path.basename(filename))[0]


def extract_preview(text, limit):
    lines = [l.strip() for l in text.splitlines()]
    body = []
    in_front = False
    started = False
    for l in lines:
        if not l:
            continue
        if l == "---" and not started:
            in_front = not in_front
            continue
        if in_front:
            continue
        if l.startswith("#") or l.startswith(">") or l.startswith("|"):
            continue
        started = True
        body.append(l)
        preview = " ".join(body)
        if len(preview) >= limit:
            break
    preview = " ".join(body)
    preview = re.sub(r"\s+", " ", preview).strip()
    return preview[:limit] + ("…" if len(preview) > limit else "")


def count_chars(text):
    # count CJK chars + latin words as one unit each
    cjk = len(re.findall(r"[\u4e00-\u9fff]", text))
    words = len(re.findall(r"[A-Za-z0-9]+", text))
    return cjk + words


def scan(root, exts, preview_len):
    rows = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if not d.startswith(".")]
        for name in filenames:
            ext = os.path.splitext(name)[1].lower()
            if ext not in exts:
                continue
            path = os.path.join(dirpath, name)
            try:
                text = read_text(path)
            except OSError as e:
                print(f"skip {path}: {e}", file=sys.stderr)
                continue
            rows.append(
                {
                    "file": os.path.relpath(path, root),
                    "title": extract_title(text, path),
                    "preview": extract_preview(text, preview_len),
                    "chars": count_chars(text),
                }
            )
    rows.sort(key=lambda r: r["file"])
    return rows


def main():
    ap = argparse.ArgumentParser(description="Scan a content corpus directory.")
    ap.add_argument("dir", help="corpus directory")
    ap.add_argument("--ext", default="", help="comma separated extensions, e.g. md,txt")
    ap.add_argument("--json", action="store_true", help="emit JSON instead of a table")
    ap.add_argument("--max-preview", type=int, default=60, help="preview length in chars")
    args = ap.parse_args()

    root = os.path.abspath(os.path.expanduser(args.dir))
    if not os.path.isdir(root):
        print(f"not a directory: {root}", file=sys.stderr)
        return 1

    exts = DEFAULT_EXTS
    if args.ext:
        exts = {
            ("." + e.strip().lstrip(".")).lower()
            for e in args.ext.split(",")
            if e.strip()
        }

    rows = scan(root, exts, args.max_preview)
    if not rows:
        print(f"no matching files under {root}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return 0

    print(f"共 {len(rows)} 篇｜目录：{root}\n")
    print("| 文件 | 标题 | 首段 | 字数 |")
    print("|---|---|---|---|")
    for r in rows:
        title = r["title"].replace("|", "／")
        preview = r["preview"].replace("|", "／")
        print(f"| {r['file']} | {title} | {preview} | {r['chars']} |")

    total = sum(r["chars"] for r in rows)
    print(f"\n合计 {total} 字｜平均 {total // len(rows)} 字/篇")
    return 0


if __name__ == "__main__":
    sys.exit(main())
