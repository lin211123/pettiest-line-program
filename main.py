#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line (<=140 chars) about the pettiest thing a piece of
software has ever done to a person, to /output/entry.txt.
"""

import os

LINE = "My phone's autocorrect changed 'I love you' to 'I loathe you' in a text to my mum, then helpfully marked it delivered."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
