#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest (u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7).

One line, 199 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "The robots moved in and now the smart fridge files bug reports about me: opened the door 41 times yesterday, zero productivity detected."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
