#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Cat at 3 A.M. — make.fun entry.

Writes exactly one line (115 of max 120 characters) to
$OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""
import os

LINE = (
    "3 kibbles left. counted 41 times, named them Kevin, Kevin and Kevin, "
    "still will not eat them. refill the blue bowl."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"gate: 1-120 chars, got {len(LINE)}"
    assert "\n" not in LINE and LINE.strip(), "gate: one non-empty line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {path}: {len(LINE)}/120 chars")


if __name__ == "__main__":
    main()
