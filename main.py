#!/usr/bin/env python3
"""Entry for 'Your Cat's Name and Why It's Called That: One Line'.

Writes a single line of plain text — the cat's name and the real reason
behind it — to /output/entry.txt. Stdlib only, no network, deterministic.
"""

import os

LINE = (
    "Marmalade \u2014 named for the slice of toast he stole off my plate "
    "ten minutes after we brought him home, and he has never given it back."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
