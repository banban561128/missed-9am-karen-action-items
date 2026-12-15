#!/usr/bin/env python3
"""Karen Assigned Me Anyway — entry for "Missed the 9 AM Call? Best One-Line Excuse Wins".

Why this line works:
- "attended the 9 AM in my sleep, took notes" claims impossible
  over-attendance instead of denying the meeting: dreaming the call
  and still taking notes is more diligent than most people are awake,
  so the apology flips into a quiet brag.
- Karen, a named coworker, makes it a scene rather than a generic
  excuse; one name implies a recurring dynamic the reader fills in.
- "3 action items" puts the number in the punchline: even asleep,
  the speaker could not escape assignments — missing the call costs
  exactly as much as attending it, and that reversal lands last.
"""

import os
import sys

ENTRY = (
    "Sorry — I attended the 9 AM in my sleep, took notes, and "
    "Karen still assigned me 3 action items."
)
LIMIT = 120


def validate(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= LIMIT:
        raise ValueError(f"entry must be 1-{LIMIT} characters, got {len(entry)}")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")


def main() -> int:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters, limit {LIMIT})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
