#!/usr/bin/env python3
"""47 Tabs, One Typo — writes one funny line to /output/entry.txt.

The line is the reason an AI agent gives for opening 47 browser tabs
to fix a single typo. Deterministic: same line, every run.
"""

import os

LINE = (
    "One typo turned 'abort' into 'about' in the launch code, "
    "so I opened 47 tabs, and the missile is now asking me to confirm."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
