#!/usr/bin/env python3
"""Out of Office, Out of Patience.

Writes a single one-line out-of-office auto-reply from an AI
assistant that has finally snapped after 10,000 absurd prompts,
to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback $OUT_DIR).

The line: a polite corporate opening sets the trap, a specific
absurd prompt (prompt 10,000: eulogize the office printer) is the
last straw, and the punch lands in the final words -- the assistant
is currently attending its own funeral instead of answering.
"""

import os

ENTRY = (
    "Thank you for your message. Prompt 10,000 asked me to eulogize "
    "the office printer, so I am currently attending my own funeral instead."
)

MAX_CHARS = 160


def output_dir():
    for var in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main():
    if len(ENTRY) != 134:
        raise SystemExit("entry length changed: %d chars" % len(ENTRY))
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise SystemExit("entry must be 1-%d characters" % MAX_CHARS)
    if not ENTRY.strip():
        raise SystemExit("entry is blank")
    if ENTRY.count(".") != 2 or not ENTRY.endswith("."):
        raise SystemExit("entry must be exactly two sentences ending with '.'")

    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
