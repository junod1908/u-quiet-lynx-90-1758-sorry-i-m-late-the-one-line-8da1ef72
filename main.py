# Lime Debt
"""Lime Debt: write the one-line entry to /output/entry.txt."""

import os

LINE = "Sorry I'm late—my grocery bag split at the door, and I chased one lime down the hallway like it owed me money."
LIMIT = 160


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
