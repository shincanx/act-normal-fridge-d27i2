#!/usr/bin/env python3
"""Act Normal — a fridge's one-line complaint about its owner.

The joke is built from a very specific domestic ritual: the panic-clean
that only happens when a parent is about to visit. All year the shelves
carry their usual archaeology of jars, spills, and good intentions, and
nobody apologizes for any of it. Then the owner's mother announces she
is arriving within the hour, and suddenly the fridge is being scrubbed
like a crime scene while its owner whispers instructions to an appliance.

That whisper is the heart of the line. "Act normal" is something you
say to an accomplice, not to a refrigerator, and it quietly promotes
the fridge from furniture to co-conspirator. The fridge has seen
everything — every midnight snack, every abandoned vegetable, every
condiment older than some friendships — and now it is expected to
perform innocence on command, as if the two of them were jointly
hiding something much worse than a messy crisper drawer.

The closing comparison, that they are hiding the same body, is
deliberately disproportionate. The gap between the tiny stakes (a
mother inspecting shelves) and the enormous guilt (shared concealment)
is where the laugh lives, and it stays human because almost everyone
has either done the panic-clean or been the reason for it.

The program itself is intentionally plain: standard library only, one
exact line, written with a single trailing newline into entry.txt
inside the directory named by MAKEFUN_OUTPUT_DIR.
"""

import os
from pathlib import Path

LINE = (
    "He only scrubs my shelves the hour before his mother arrives, "
    "then whispers 'act normal' like we're accomplices hiding the same body."
)


def main() -> None:
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
