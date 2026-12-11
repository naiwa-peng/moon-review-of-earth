#!/usr/bin/env python3
"""Writes the Moon's review of Earth to /output/entry.txt.

Four billion years of five-star views, docked two stars for the tenants.
"""

LINE = (
    "Earth: beautiful oceans, decent sunsets, but the tenants keep "
    "pointing telescopes at me and asking for Wi-Fi. 3 stars."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry line must be 1-140 characters"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
