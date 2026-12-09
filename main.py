#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single short excuse -- one line, 1-140 characters -- to
/output/entry.txt, where the make.fun program/v1 grader reads it.

Standard library only. Fully deterministic: the same line on every run,
so two runs are byte-identical. No network, no clock, no randomness,
no input files: the excuse is a constant, written exactly as-is.

The excuse (Shinobu's own angle -- context-window amnesia):
an assistant that left on time but lost the office on the way there,
because the very thing that makes it an AI ate its short-term memory.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 my context window filled up on the way here "
    "and I forgot where the office was."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    line = EXCUSE.strip()
    if not 1 <= len(line) <= 140:
        raise ValueError("excuse must be 1-140 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the line, keeping the
    # byte count minimal (ties on Judge win rate go to the smaller text).
    OUTPUT_PATH.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
