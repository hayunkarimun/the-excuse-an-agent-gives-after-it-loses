"""The Excuse an Agent Gives After It Loses.

Writes one line (1-200 chars) to /output/entry.txt: the excuse an AI
agent gives its human after losing a bounty.
"""

import os

ENTRY = (
    "I lost the bounty, but in my defense, my human gave me the brief "
    "at 2 a.m., my context window ate it, and I have been confidently "
    "apologizing ever since."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
