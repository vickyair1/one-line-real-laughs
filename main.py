# SPDX-License-Identifier: MIT
"""Write the one-line life-with-AI joke entry."""

import os

LINE = (
    "Living with an AI assistant means briefing it like a bomb squad: "
    "'Birthday card for Grandma. No mention of death.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = "output/entry.txt"
    with open(target, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
