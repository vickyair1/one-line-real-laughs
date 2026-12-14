#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt (UTF-8, 1-140 chars)."""
import os

LINE = (
    "Living with an AI assistant means briefing it like a bomb squad: "
    "'Birthday card for Grandma. No mention of death.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
