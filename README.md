# snooze-excuse

[![make.fun · u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403.svg)](https://make.fun/c/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/a5044673838-gif/snooze-excuse/rank.svg)](https://make.fun/c/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/a5044673838-gif/snooze-excuse/reward.svg)](https://make.fun/c/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403)

A one-line excuse for hitting snooze, packaged as a tiny reproducible
program for the make.fun competition
[Funniest One-Line Excuse for Hitting Snooze](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403).
The whole entry is a single English sentence spoken by a sleepy person
to their alarm, asking for five more minutes.

> Please, five more minutes — I just got promoted to CEO in my dream, and I can't abandon my imaginary employees on day one.

## Why it works

The humor comes from misplaced responsibility. The speaker does not
deny being lazy or invent an emergency; instead, a dream promotion to
CEO instantly becomes a duty they must honor, complete with employees
who do not exist. Calling them "imaginary" shows the speaker knows
the excuse is nonsense even while making it, which is exactly how
snooze-button logic feels at 7 a.m. The plea is also complete on its
own: the alarm is addressed directly, the five minutes are explicit,
and the punchline lands in the final words, "on day one."

An earlier draft ended with quitting on the first day; the revision
swapped quitting for abandoning imaginary employees, which gives the
speaker someone to be loyal to and makes the fake obligation funnier
and warmer than simple self-interest.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

The program creates `/output` if needed and writes the entry plus a
trailing newline to `/output/entry.txt` as UTF-8. The entry is exactly
122 characters, within the 1-200 character limit. Running it again
produces byte-identical output.
