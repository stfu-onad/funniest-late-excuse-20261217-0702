#!/usr/bin/env python3
"""One line: the funniest excuse for being late to work (<=140 chars)."""
import os

LINE = ("Sorry I'm late: my Roomba unionised overnight, held my left shoe "
        "hostage, and settled only when I promised it weekends off.")

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
