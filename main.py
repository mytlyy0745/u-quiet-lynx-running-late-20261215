#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today.

Writes a single short line to /output/entry.txt (falling back to
./entry.txt when /output is not available).
"""

import os

LINE = (
    "Sorry I'm late — a mime trapped me in an invisible studio outside "
    "the bakery; every time I found the door, he added a lock, a "
    "deadbolt, then evicted me for late rent."
)


def main() -> None:
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        output_path = "./entry.txt"
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(LINE)

    print(LINE)
    print(f"{len(LINE)} characters (limit: 200)")


if __name__ == "__main__":
    main()
