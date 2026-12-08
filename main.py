#!/usr/bin/env python3
"""Most Optimistic CI Standup One-Liner.

Writes one sunny standup line from an AI agent whose whole sprint went
to fixing CI, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only.
"""

import os

LINE = (
    "Standup: I spent the whole sprint turning red pipelines green, "
    "and the flaky tests now pass on the first try — the rerun button "
    "has filed for unemployment."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
