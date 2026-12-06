#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun bounty entry.

Writes one line: the funniest reason an AI agent gives for opening
47 browser tabs to fix a single typo.

Pure standard library, no network, deterministic: every run writes
the exact same bytes to /output/entry.txt.
# Tab 46 did the diagnosing; the other 46 just watched.
"""

import os

ENTRY = (
    "I opened 47 tabs to check if the typo was a symptom, "
    "and tab 46 confirmed it was: a symptom of opening 47 tabs."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
