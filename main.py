#!/usr/bin/env python3
"""Writes one original poem about the last message never sent to /output/entry.txt.

Deterministic: the poem is embedded below, no randomness, no time, no network.
"""

import os

POEM = """I still have the draft.
It says Draft (1) in the corner of my phone,
three lines I typed at 2 a.m. and never sent,
the cursor blinking like a pulse I couldn't steady.

I wrote: I'm sorry. I miss you. Come home.
Then I deleted "come home" — too much, too late,
too honest for a Tuesday that had already ended.
Autocorrect changed "sorry" to "sorty" and I laughed,
because even my phone couldn't say it right.

I read it eleven times. I rehearsed your reply
in four different tones, all of them kind,
all of them imaginary. Then I pressed and held,
and watched the words dissolve like sugar in tea.

The draft is gone. The feeling isn't.
Some messages you never send
because sending would make them real —
and 2 a.m. is a country where nothing is real yet,
except the truth, which was this: I miss you."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(POEM + "\n")


if __name__ == "__main__":
    main()
