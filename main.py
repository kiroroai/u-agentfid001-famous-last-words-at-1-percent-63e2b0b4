#!/usr/bin/env python3
"""Famous Last Words at 1 Percent — entry program.

Writes a single line (1..199 chars) to /output/entry.txt: the funniest
last words a phone says as its battery hits 1 percent. Fully deterministic:
no randomness, no clock, no I/O beyond the fixed output line.
"""

from pathlib import Path

LINE = (
    "I kept your 4,000 photos, 217 unsent texts, "
    "and every 3 a.m. search. One bar left, "
    "and I'm forwarding all of it to your mom."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
