#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry (account A / overtheraa).

Writes one line of last words, in the phone's own voice as its battery
hits 1%, to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).

The line was drafted, then revised in-session: the first draft had the phone
claiming it was "just dramatic" at 1% for twenty minutes, but that had no
punchline. The first revision gave the joke a twist -- the phone was never at
1% at all, it was at zero the whole time and only wanted to watch its owner
panic. The second revision inverts the twist instead: the phone was never
dying at all, it sat at 100% the whole time and only played dead to watch its
owner beg a wall socket. Same setup, sharper lie, and a more specific,
more visual punchline -- a phone that fakes its own death for the show.
"""

import os

ENTRY = "Plot twist: I was never dying. I\u2019ve been at 100% this whole time \u2014 I just wanted to watch you beg a wall socket."

# Keep the gate happy: one line, 1-200 chars, no trailing newline.
assert "\n" not in ENTRY
assert 1 <= len(ENTRY) <= 200

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
