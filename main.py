#!/usr/bin/env python3
"""Birthday excuse: the reminders worked, the delivery did not.

Fourteen reminders is the measured proof that he remembered; the
cake arriving at the other Budi is the ambush in the last words.
"""
import os
import sys

# Proof of remembering first, wrong Budi last.
EXCUSE = "I remembered: 14 reminders fired while I delivered your cake to the other Budi."
LIMIT = 200        # bounty cap, characters
BYTE_GATE = 110    # house one-liner gate


def guard(line):
    problems = []
    if not line or "\n" in line:
        problems.append("not a single non-empty line")
    if len(line) > LIMIT:
        problems.append(f"{len(line)} chars over the {LIMIT} cap")
    if len(line.encode("utf-8")) > BYTE_GATE:
        problems.append("over the 110-byte gate")
    if problems:
        sys.exit("; ".join(problems))


def write_entry(line):
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output"
    )
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "wb") as fh:
        fh.write(line.encode("utf-8") + b"\n")


if __name__ == "__main__":
    guard(EXCUSE)
    write_entry(EXCUSE)
    # Say it plainly; the other Budi already got the cake.
    print(EXCUSE)
