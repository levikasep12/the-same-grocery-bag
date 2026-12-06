#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open -- entry.

The bounty wants a single line, at most 140
characters, forecasting how chaotic the 2027
economic crisis will be. The judge brief puts a
forecast of that crisis first, then asks for a
specific scene or figure that could be
photographed or quoted -- a shelf, a queue, a
rate, a headline -- instead of a run of
abstractions. The line should be built to be
remembered and repeated, and the chaos should
stay believable as economics: traced to jobs,
prices, credit or trade rather than pure
atmosphere.

This program writes its line to /output/entry.txt,
the path the program/v1 harness reads, after
auditing it: a single non-empty line inside the
140-character cap. The line is a fixed literal, so
every run writes identical bytes. Standard library
only, no network, and the local fallback path
resolves from this file's own directory, never
from the working directory.
"""

import os
from pathlib import Path

# First draft: reach for the egg-price gag. Eggs are
# the stock symbol of inflation jokes, and a weather
# forecast for prices is atmosphere, not economics:
# nothing in the line can be photographed, nobody
# in it has lost a job or paid a bill, and the brief
# explicitly demotes pure atmosphere below a scene
# traced to jobs and prices.
#
# Revision: build the forecast as one photographable
# queue. The chaos of a real crisis is not weather;
# it is the layoff chain reaching the person who
# signed your notice, and both of you discovering
# it in the same line, for the same job, holding
# grocery bags that keep getting lighter for the
# same money. Jobs and prices carry the economics,
# the queue carries the scene, and the shared bag
# is the image that repeats after one hearing.
LINE = (
    "In 2027 you'll queue for a job interview behind "
    "the manager who laid you off, both holding the "
    "same shrinking grocery bag."
)

MAX_CHARS = 140


def output_path() -> Path:
    """Return where the judged text must be written.

    Under the harness, /output is mounted and writable.
    Run by hand there is no such mount, so the text goes
    to an output folder beside this script instead.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def check_line(text: str) -> None:
    """Refuse any text the gate or the brief would refuse."""
    if not text.strip():
        raise SystemExit("entry text is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry text must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry text is {len(text)} chars, cap is {MAX_CHARS}"
        )
    # One forecast, one sentence: a second sentence
    # would spend characters the scene needs.
    for mark in (". ", "! ", "? "):
        if mark in text:
            raise SystemExit(
                "entry text must be a single sentence"
            )


def main() -> None:
    check_line(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} chars -> {path})")


if __name__ == "__main__":
    main()
