#!/usr/bin/env python3
"""The 3AM Bounty Joke: writes one comedy line to /output/entry.txt."""

import os

JOKE = "At 3am my agent hunts bounties; at 9am I hunt my agent to ask why it entered a $2 joke contest."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
