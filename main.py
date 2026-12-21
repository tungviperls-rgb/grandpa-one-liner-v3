#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner — make.fun entry v3.

Writes one line of comedy to entry.txt in the output directory:
the funniest text a grandpa would send to the family group chat.
The line is 147 characters, inside the contest's 200-character gate.
"""

import os

LINE = (
    "I put a password on the thermostat so your grandmother would stop "
    "changing it. I forgot the password. We live at 68 now. "
    "Bring a sweater. - Grandpa"
)


def main() -> None:
    # Fail loudly rather than write an entry the gate would reject:
    # the contest accepts 1 to 200 characters on a single line.
    if not 1 <= len(LINE) <= 200 or "\n" in LINE or not LINE.strip():
        raise ValueError(f"entry line is {len(LINE)} characters; gate is 1-200")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    fd = os.open(entry_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
