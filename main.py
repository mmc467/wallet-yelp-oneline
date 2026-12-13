#!/usr/bin/env python3
"""One-line entry for the make.fun wallet Yelp review competition."""

import os

LINE = "★☆☆☆☆ I'm his wallet: he pays $14.99/mo to meditate about money stress, then woke me at 2:07 a.m. for an $89 garlic press he calls 'emergency equipment.' Would not recommend. Cannot leave."


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
