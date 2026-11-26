#!/usr/bin/env python3
"""Entry program for the make.fun contest "One Word From Grandma".

The program writes the one word grandma says — "Seconds" — to
entry.txt in the output directory. Not a question, a command:
when grandma says it, you take seconds.

Python 3, standard library only. Deterministic: the same bytes
are written on every run.
"""

import os

ENTRY_TEXT = "Seconds"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
