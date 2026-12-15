"""A dream meeting that still generated real homework.

The joke stacks three escalations. First, sleeping through the 9 AM
call becomes attending it inside a dream. Next, the sleeper even took
notes, which nobody does voluntarily. Last comes Karen, the coworker
every office recognizes, handing out exactly 3 action items anyway.
A named person plus a small precise count makes the absurd claim
feel like a genuine status update, and the final clause lands the
twist: even unconscious, you cannot escape Karen's task list.
"""

import os
import sys

ENTRY = (
    "Sorry — I attended the 9 AM in my sleep, took notes, "
    "and Karen still assigned me 3 action items."
)
LIMIT = 120


def check(text):
    problems = []
    if not text:
        problems.append("entry is empty")
    if "  " in text:
        problems.append("entry contains a double space")
    if "\n" in text or "\r" in text:
        problems.append("entry must stay on a single line")
    if text != text.strip():
        problems.append("entry has stray edge whitespace")
    if len(text) > LIMIT:
        problems.append(f"entry is {len(text)} chars, cap is {LIMIT}")
    return problems


def main():
    issues = check(ENTRY)
    if issues:
        for issue in issues:
            print(f"invalid: {issue}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)
    print(f"{len(ENTRY)}/{LIMIT} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
