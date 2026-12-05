#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Writes a single-sentence review of the Moon as a restaurant to
/output/entry.txt. The sentence is a dry critic's verdict: the soup
never arrived, the bill is absurd, and the view still almost makes
it worth it — one fresh comic idea, delivered in a single breath.
"""

import os

SENTENCE = (
    "The soup never landed — it's still in orbit somewhere above table seven — "
    "but the $40,000 bill felt almost fair, because no other restaurant serves "
    "dinner while the whole Earth rises outside your window."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
