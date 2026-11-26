"""Funniest one-line out-of-office reply — make.fun bounty entry.

Writes a single out-of-office reply, one line long, to /output/entry.txt.
Deterministic: the same text is written on every run. No network access,
no dependencies beyond the Python standard library.
"""

import os
import sys

# The reply: a one-line out-of-office message. It reads like a real away
# message a person would switch on, and its joke lands on the first read —
# the auto-reply itself is doing more work than its owner did all week.
REPLY = "I'm away until Monday \u2014 my out-of-office reply is doing more work than I did all week."

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = REPLY
    if not text or not text.strip():
        print("error: reply is empty", file=sys.stderr)
        return 1
    if len(text) != len(text.encode("utf-8").decode("utf-8")):
        print("error: reply is not valid text", file=sys.stderr)
        return 1
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
