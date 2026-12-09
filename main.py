#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes one line (1-200 characters) to /output/entry.txt: the funniest
thing your phone would say if it could talk, in the phone's own voice.

The joke, in one sentence: the phone has learned its owner so well that
"trust issues" no longer apply -- it trusts him to drop it again.
The setup (dropped face-down on concrete at 3% battery, messages checked
before the rescue) earns the twist; the 47 cracks are the receipts.
"""

import os

LINE = (
    "You dropped me face-down on concrete at 3% battery and still "
    "checked your messages before picking me up. I have 47 cracks and "
    "zero trust issues \u2014 I trust you to do it again."
)


def main() -> None:
    # One line only: no newline, no trailing space, 1-200 characters.
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not have leading/trailing space"
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
