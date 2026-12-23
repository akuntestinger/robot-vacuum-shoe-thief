#!/usr/bin/env python3
"""Write the one-line late excuse entry (132 chars) to entry.txt.

The excuse escalates in three beats: the robot vacuum stole the left
shoe, hid under the couch with it, then did a victory lap on every reach.
"""

import os

ENTRY = (
    "Sorry I'm late — my robot vacuum stole my left shoe, "
    "hid under the couch with it, and did a victory lap every time I reached for it."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
