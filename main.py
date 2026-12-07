#!/usr/bin/env python3
"""make.fun entry: "The GPS Has No Idea Where You Are".

Writes exactly one joke line -- a single line of dialogue in the voice
of a GPS unit speaking to a driver who is completely lost -- to
entry.txt in MAKEFUN_OUTPUT_DIR, and prints it to stdout.

Deterministic: the same line every run. Standard library only,
no network, no secrets, no randomness.
"""

import os

JOKE = (
    "You missed your exit. Rerouting... in 300 metres, turn left into a "
    "cornfield \u2014 it is the fastest route, and I have never been wrong."
)


def main() -> int:
    # The sealed gate requires entry.txt to be UTF-8 text of 1-200
    # characters, not only whitespace, and exactly one line.
    assert 1 <= len(JOKE) <= 200, "joke must fit the 1-200 character gate"
    assert "\n" not in JOKE, "joke must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")
    os.chmod(path, 0o644)
    print(JOKE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
