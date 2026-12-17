#!/usr/bin/env python3
"""Write the entry line for the "Just One More Dependency" bounty."""

import os

LINE = (
    "Just one tiny helper to pad a string — its 400 transitive friends "
    "can move into node_modules and we'll call it architecture."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
