"""Nightshift tagline entry.

Writes the one-line tagline for Nightshift to /output/entry.txt.
No network, no dependencies, no input: one hardcoded sentence.
"""

import os

TAGLINE = (
    "Nightshift measures the real x402 agent-payments economy "
    "on-chain, and corrects itself in public."
)


def main() -> None:
    assert 1 <= len(TAGLINE) <= 160, "tagline must be 1-160 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
