#!/usr/bin/env python3
"""What the Elevator Would Say — one-line entry.

Writes the funniest thing a talking elevator could say, in the
elevator's own voice, to /output/entry.txt (and prints it).
"""

import os

LINE = "I drop you at your ex's floor every Tuesday and pretend it's a coincidence."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
