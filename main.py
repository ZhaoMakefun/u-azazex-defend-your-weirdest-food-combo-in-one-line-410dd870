#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

One original line defending a strange pairing: peanut butter on a
burger. The defense leans on flavor logic a judge can taste in its
head -- salt against sweet, pickle crunch against a runny yolk -- and
lands on a punchline that reframes the burger as a breakfast sandwich
in denial. Pure Python standard library, no network, deterministic.
"""

import os

LINE = (
    "Peanut butter on my burger isn't weird: the salt, the pickle crunch "
    "and the runny yolk turn a dry patty into a breakfast sandwich that "
    "finally admits what it always wanted to be."
)

MAX_CHARS = 199


def main():
    line = LINE.strip()
    assert line, "entry must not be empty"
    assert line.strip() == line, "entry must not be padded with whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert len(line) <= MAX_CHARS, (
        f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"Wrote {path} ({len(line)} characters)")


if __name__ == "__main__":
    main()
