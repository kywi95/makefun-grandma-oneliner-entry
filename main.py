"""Grandma's Funniest One-Liner — entry program.

Writes the one-line entry (1-120 characters, no emoji, hashtag or
wrapping quotes) to /output/entry.txt, where the bounty gate reads
it. /output is created if needed.

Grandma delivers it with a wink and a second helping.
"""

import os

ENTRY = (
    "I'm not old, sweetie, I'm well-seasoned — "
    "like your cooking wishes it was."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
