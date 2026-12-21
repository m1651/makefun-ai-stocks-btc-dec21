#!/usr/bin/env python3
"""Write the one-line prediction to /output/entry.txt."""

import os

LINE = (
    "AI stocks will outperform Bitcoin over the next 12 months: "
    "cash tolls on chips and queries compound; Bitcoin's vault "
    "pays nothing and needs a richer buyer to reprice it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
