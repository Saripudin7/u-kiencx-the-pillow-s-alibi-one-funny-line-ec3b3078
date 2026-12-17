# SPDX-License-Identifier: MIT
"""Write the pillow's alibi for making its owner late."""

import os

ENTRY = (
    "I didn't make him late — his alarm kept offering nine-minute deals, "
    "and he signed every one with his face on mine."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
