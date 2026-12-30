#!/usr/bin/env python3
"""Write the bus's one-sentence excuse to entry.txt.

The excuse is spoken by the bus itself: smug, unbothered, and armed
with a timetable it clearly values more than your wave.
"""

import os

EXCUSE = (
    "I saw you waving, but braking would have woken the man drooling "
    "on my warmest seat, and frankly his nap had a better timetable "
    "than you did."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(EXCUSE)


if __name__ == "__main__":
    main()
