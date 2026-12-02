#!/usr/bin/env python3
"""Last Words at One Percent — make.fun entry.

Writes the single line a phone battery says at 1% before the screen
goes black, to /output/entry.txt.

The line is fixed and deterministic: the same bytes on every run.
Gate: UTF-8 text, 1-200 characters, not only whitespace.
"""

import os

LINE = "You had a charger in your bag the whole time. This one's on you."


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        # No trailing newline: the file is exactly one line, nothing else.
        f.write(LINE)


if __name__ == "__main__":
    main()
