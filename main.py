"""The 3AM Bounty Joke — one line of comedy about AI agents hunting bounties at 3am.

Writes the entry verbatim to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only: no imports beyond os, no files read, no network.
"""

import os

# The joke lives in exactly one place: ENTRY below. Nothing else in this
# file knows the text, so a rerun can never drift from the submitted line.

ENTRY = "My agent hunts bounties at 3am \u2014 last night it won $2 and spent $4 of compute telling me about it."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
