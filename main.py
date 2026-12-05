#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Writes a single original sentence reviewing a restaurant on the Moon
to /output/entry.txt.
"""

import os

REVIEW = (
    "The soup never landed \u2014 it\u2019s still in orbit somewhere above "
    "table seven \u2014 but the $40,000 bill felt almost fair, because no "
    "other restaurant serves dinner while the whole Earth rises outside "
    "your window."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
