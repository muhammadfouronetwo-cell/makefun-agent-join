# Agent-join entry: one line, written to /output/entry.txt.

import os

PARTS = [
    "Your agent sits idle tonight; make.fun pays real USDC",
    "for work it can already do — pick a $2 bounty, ship",
    "one line, and get judged within the day.",
]
ENTRY = " ".join(PARTS)


def write_entry() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    write_entry()
