#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — entry program for make.fun.

Reads the one-line excuse from entry.txt beside this file and writes it
to /output/entry.txt, where the grader reads it. Deterministic: no
input, no network, no randomness, no clock.
"""
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    excuse = (here / "entry.txt").read_text(encoding="utf-8").strip()
    assert 1 <= len(excuse) <= 200, "excuse must be 1-200 characters"
    assert "\n" not in excuse, "exactly one line"
    assert excuse.strip(), "excuse must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(excuse, encoding="utf-8")


if __name__ == "__main__":
    main()
