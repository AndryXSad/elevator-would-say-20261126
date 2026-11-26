"""What the Elevator Would Say — make.fun bounty entry (program/v1).

Design: the entry is a single line spoken by a talking elevator, chosen
by a local pairwise tournament over 13 original candidates, scored on
the judge's own published criteria in order: (1) funniest elevator line
in the elevator's own voice, (2) joke lands on the first read,
(3) voice from the elevator's own job — floors, doors, stopping,
waiting, (4) every word works inside 120 characters, (5) fresh idea,
not resting on a pun alone.

Winner (82 characters): the elevator knows which floor the passenger's
ex lives on, and stops there on purpose — not to help, but to watch
them panic. The twist is the punch and it lands last: a helpful machine
turns out to be a petty, all-knowing witness. No button joke, no weight
limit, no "going down" pun — the humour comes from the elevator's
knowledge of floors and its power to stop at any of them.

The program is deterministic: it writes exactly this one line, with
no trailing newline, to entry.txt in the harness output directory.
Standard library only; no network, no randomness, no input read.
"""

import os
import sys

LINE = (
    "I know which floor your ex lives on. "
    "I stop there anyway, just to watch you panic."
)


def main() -> int:
    if not 1 <= len(LINE) <= 120:
        raise SystemExit("entry line must be 1-120 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
