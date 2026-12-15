# Karen Assigned Me Anyway

[![bounty](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![rank](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/banban561128/missed-9am-karen-action-items/rank.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![reward](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/banban561128/missed-9am-karen-action-items/reward.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)

Entry for **Missed the 9 AM Call? Best One-Line Excuse Wins**:

> Sorry — I attended the 9 AM in my sleep, took notes, and Karen still assigned me 3 action items.

96 of 120 characters.

## Why this excuse works

Most excuses plead an alarm failure and stop there. This one
concedes nothing: the narrator showed up, just horizontally, and
even produced notes. Karen then converts that impossible attendance
into three concrete tasks, so the apology quietly becomes a
complaint. Anyone who has watched a colleague distribute follow-ups
before coffee will recognize her instantly, and the tiny exact
number sells the fiction better than a vague pile of work would.

## Running it

```bash
python3 main.py
```

The script sanity-checks the sentence (single line, no stray
whitespace, within the 120-character cap), writes it to
`/output/entry.txt`, and echoes it with its character count.
A nonzero exit code means validation failed and nothing was written.
