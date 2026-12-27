# The Parrot Told My Boss
"""The Parrot Told My Boss: write the one-line entry to /output/entry.txt."""

import os

LINE = "Your message landed while I was hand-feeding a neighbor's parrot, which repeated it to my boss before I replied."
LIMIT = 160


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
