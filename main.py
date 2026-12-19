"""Last cookie excuse entry.

At most one hundred twenty characters, family-friendly:
a rescue from staleness, with crumbs as mourning clothes.
"""

import os

LINE = (
    "I didn't eat the last cookie; I rescued it from going "
    "stale, and these crumbs are simply my mourning clothes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
