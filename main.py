#!/usr/bin/env python3
"""Drafts - A Poem for the Last Message You Never Sent.

Entrypoint for the make.fun bounty entry. Writes the poem to
/output/entry.txt and validates it is 1-1000 characters of plain
UTF-8 text. Stdlib only, no network, no dependencies.
"""

import os
import sys

POEM = """Drafts

At 2 a.m. I typed it out in full —
I miss you, and the rest of it, the part
where I admit the door is still unlocked,
where I say come back, and mean it.

The cursor blinked. The room was dark
except the phone, a small lit window
I kept open to a house I no longer live in.

I read it back until the words went thin,
then thumbed each line away, one slow delete,
as if untyping it could unfeel it.

By morning it was gone, but not quite gone —
somewhere in drafts, a ghost with my name on it,
waiting on a thumb brave enough to send
the sentence my heart already knows by heart."""


def main() -> int:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)

    # Write as plain UTF-8 text. The poem ends with a trailing newline,
    # matching the original entry (587 characters total).
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(POEM + "\n")

    # Validate: read it back and confirm it passes the 1-1000 character gate.
    with open(out_path, "r", encoding="utf-8") as f:
        text = f.read()

    if not 1 <= len(text) <= 1000:
        print(
            f"error: entry is {len(text)} characters, "
            "must be between 1 and 1000",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {out_path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
