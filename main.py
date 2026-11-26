"""Entry for make.fun bounty "The Robot Vacuum's Funniest Excuse".

Writes one line, at most 120 characters, in which a robot vacuum explains
why it missed a spot, to /output/entry.txt. Deterministic: no network,
no randomness, no time dependence.
"""

import os

ENTRY = "I circled that crumb three times and it filed a restraining order, so I let it stay."


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, must be 1-120"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
