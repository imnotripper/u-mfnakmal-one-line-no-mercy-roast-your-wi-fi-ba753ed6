#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi — the dropout with perfect timing.

Writes a single 117-character roast to /output/entry.txt. The line names the
most humiliating Wi-Fi betrayal there is: the connection dies the exact second
the boss says your name on a call — then returns like nothing happened, the
router's shamelessness doing the second half of the joke.
"""

import os
import sys

ENTRY = (
    "My Wi-Fi's favourite trick is dying the moment the boss says my name "
    "on a call, then returning like nothing happened."
)

OUTPUT_PATH = "/output/entry.txt"


def self_check(entry: str) -> None:
    """Fail loudly if the line breaks any competition gate."""
    if not entry or not entry.strip():
        raise ValueError("entry is blank")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 180:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-180")
    if "  " in entry:
        raise ValueError("entry has a double space (check the split literal)")
    if "Wi-Fi" not in entry:
        raise ValueError("entry must roast the entrant's own Wi-Fi")
    if "boss" not in entry:
        raise ValueError("entry must carry the boss-says-your-name timing")
    if not entry.endswith("like nothing happened."):
        raise ValueError("entry must snap shut on the shameless return")


def main() -> int:
    self_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be the line, byte for byte.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError("verification failed: /output/entry.txt does not match ENTRY")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars] -> {OUTPUT_PATH}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
