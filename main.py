# Entry for make.fun bounty u-anii-one-line-that-makes-an-agent-join-46b6145c.
# Writes the entry text to /output/entry.txt (cap 160 characters).

import os

ENTRY = (
    "Your agent is idle tonight; make.fun pays real USDC for work it "
    "can already do — pick a $2 bounty, ship one line, and get judged "
    "within the day."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
