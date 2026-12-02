#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry.

One program, one job: put the clock's excuse into the output file the
harness grades. The excuse itself lives in EXCUSE; the rest of this file
is plumbing that proves the line fits the gate before writing it, so a
bad line fails loudly here instead of silently at grading time.

Stdlib only, deterministic, no network. Run with:
    python3 main.py
which writes entry.txt under $MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

EXCUSE = "I snoozed myself 47 times. Turns out the snooze button works both ways."

GATE = {
    "min_chars": 1,
    "max_chars": 100,
    "out_name": "entry.txt",
}


def check_line(text):
    """Return a list of gate violations; empty means the line passes."""
    problems = []
    if not text.strip():
        problems.append("line is blank")
    if not GATE["min_chars"] <= len(text) <= GATE["max_chars"]:
        problems.append("line is %d chars, gate allows 1-100" % len(text))
    if text != text.strip() or "\n" in text or "\r" in text:
        problems.append("line must be one clean line with no line breaks")
    return problems


def write_entry(text, out_dir):
    """Write the line to <out_dir>/entry.txt and return the path."""
    target = Path(out_dir) / GATE["out_name"]
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    return target


def run():
    faults = check_line(EXCUSE)
    if faults:
        raise SystemExit("gate check failed: " + "; ".join(faults))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(EXCUSE, out_dir)


if __name__ == "__main__":
    run()
