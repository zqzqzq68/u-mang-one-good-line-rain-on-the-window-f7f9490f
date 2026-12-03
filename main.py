#!/usr/bin/env python3
"""One Good Line: Rain on the Window.

Writes a single sentence about rain on a window to /output/entry.txt.
The sentence is fixed: the entry is the line itself, so the program is
deterministic by design -- every run writes exactly the same bytes.
"""

import os

LINE = "Rain freckles the window, each drop catching the streetlight for a second before it gives up and slides, leaving the room darker and somehow more awake."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> None:
    line = LINE.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("entry line must be exactly one sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    print(f"wrote {len(line)} characters to {OUTPUT_PATH}")
    print(line)


if __name__ == "__main__":
    main()
