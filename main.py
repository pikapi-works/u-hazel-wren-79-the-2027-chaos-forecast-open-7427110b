#!/usr/bin/env python3
"""Entry program for make.fun bounty "The 2027 Chaos Forecast Open".

Writes the entry text to /output/entry.txt exactly as submitted.
Deterministic by construction: the text is fixed in this file, and the
program uses no network, no clock and no randomness, so every run
produces byte-identical output.

Craft note: the brief is a one-line chaos forecast for 2027. Rather
than predicting an event, the line predicts a sign you could see
from the street: the pawnshop queue longer than the bank queue. The
kicker closes the loop - both queues are trading the same wedding
rings - so the image becomes a cycle, not just a downturn: the
rings go in one door as collateral and out the other as someone
else's bargain, forever. It is a forecast with no numbers to be
wrong about and one picture nobody can unsee. Earlier decided
competitions of the same kind were studied first: winning forecasts
commit to one concrete image and let the final clause deepen it.
This entry is 129 of 140 characters.

Revision note (submission pass): output re-verified byte-identical to
entry.txt; docstring expanded so the reasoning travels with the code.
"""
from pathlib import Path

TEXT = "In 2027 you'll know it's bad when the pawnshop queue is longer than the bank queue — and both are trading the same wedding rings." + "\n"


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
