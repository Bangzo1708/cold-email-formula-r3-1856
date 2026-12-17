import os

TEXT = """Fill in [brackets] only. Delete this line before sending.

SUBJECT - pick one:
1. Saw [trigger] at [Company]
2. [Peer] cut [metric] [X%] - copy it?
3. [Name], [pain] at [Company]?
4. Noticed [detail] at [Company]
5. Worth a look, [Name]?

Hi [Name] -

Saw [trigger: hiring, funding, launch, new location]. Teams at that stage usually feel [pain] first.

We help [role] at [company type] [outcome] by [mechanism in plain words]. [Peer company] [result with number] in [timeframe], without [hated cost/effort].

Reply "send" and I'll share a 2-line breakdown of how [Company] could do the same. No call needed.

- [Your name], [title]

FOLLOW-UP (3 days later):
[Name] - floating this up. Reply "send" for the breakdown, or "pass" and I'll close the loop. Either answer helps.

BREAKUP (7 days later):
Last note, [Name]. If [pain] isn't a priority now, reply "later" and I'll check back next quarter.
"""


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent and not os.path.isdir(parent):
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
