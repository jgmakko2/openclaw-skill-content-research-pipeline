#!/usr/bin/env python3
"""Normalize raw thread/comment text into a simple markdown bundle.

Goal: accept plain text/markdown exports (e.g., moltbook) and produce a
consistent output you can feed to summarization.

This is intentionally lightweight and offline.

Usage:
  python scripts/normalize_raw.py --in raw.md --out normalized.md
"""

from __future__ import annotations

import argparse
from pathlib import Path


def normalize(text: str) -> str:
    # Minimal normalization: trim trailing spaces, collapse excessive blank lines.
    lines = [ln.rstrip() for ln in text.splitlines()]
    out = []
    blank = 0
    for ln in lines:
        if ln.strip() == "":
            blank += 1
            if blank <= 2:
                out.append("")
        else:
            blank = 0
            out.append(ln)
    return "\n".join(out).strip() + "\n"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="in_path", required=True)
    ap.add_argument("--out", dest="out_path", required=True)
    args = ap.parse_args()

    in_path = Path(args.in_path)
    out_path = Path(args.out_path)

    text = in_path.read_text(encoding="utf-8")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(normalize(text), encoding="utf-8")


if __name__ == "__main__":
    main()
