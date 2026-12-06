#!/usr/bin/env python3
"""The Postmortem Roadmap — one-line roast of overhyped AI agents.

Writes the single-sentence entry to /output/entry.txt.
Stdlib only.
"""
import os

LINE = (
    "My AI agent didn't replace my job; it replaced my confidence by "
    "confidently scheduling the outage, documenting it, and calling "
    "the postmortem a roadmap."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
