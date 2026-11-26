"""Famous Last Words: The Funniest Epitaph.

Writes one fixed epitaph line to entry.txt in the output directory.
The line is a single line of famous last words, 37 characters, well
under the 150-character gate, and it is written exactly the same on
every run: no clock, no randomness, no network, no model calls,
standard library only.

The joke: the sentence dies mid-sentence, exactly as its speaker did.
The em dash cuts the line off where the life stopped, so the epitaph
enacts its own last words instead of describing them.

Local run:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import sys


EPITAPH = "I died as I lived: mid-sentence, and\u2014"

MAX_CHARS = 150


def check_line(line):
    """Refuse anything that would fail the gate, before writing."""
    if not line or not line.strip():
        raise ValueError("epitaph line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError("epitaph line is %d chars, over %d" % (len(line), MAX_CHARS))
    if "\n" in line or "\r" in line:
        raise ValueError("epitaph line must be a single line")
    return line


def output_path():
    """Where the grader expects the text: $MAKEFUN_OUTPUT_DIR, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main(argv):
    line = check_line(EPITAPH)
    if len(argv) > 1:
        target = argv[1]
    else:
        target = output_path()
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        # No trailing newline: the gate counts the file's characters,
        # so the file holds exactly the epitaph line, nothing more.
        handle.write(line)
    sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
