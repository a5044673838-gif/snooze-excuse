#!/usr/bin/env python3
"""Write the one-line snooze excuse to /output/entry.txt.

The joke works in three beats. First, the speaker begs the alarm
directly: "Please, five more minutes". Second, the excuse escalates
absurdly — in the dream they were just promoted to CEO, the highest
possible rank, only seconds ago. Third comes the punchline: instead
of admitting laziness, the speaker frames staying asleep as loyalty,
refusing to abandon their "imaginary employees" on day one. That
word "imaginary" is the tell that even half-asleep, they know none of
this is real — and are negotiating anyway.

The entry is one English sentence of 122 characters, within the
competition's 1-200 character limit. It needs no props, links, or
setup: a sleepy person, an alarm, and a five-minute plea.
"""

from pathlib import Path

ENTRY = (
    "Please, five more minutes — I just got promoted to CEO in my dream, "
    "and I can't abandon my imaginary employees on day one."
)


def main() -> None:
    """Write ENTRY plus a trailing newline to /output/entry.txt."""
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
