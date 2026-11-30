"""Fortune in One Breath — one fortune-cookie line for a human living in 2026.

Writes the fortune to /output/entry.txt. Stdlib only; deterministic.
"""

import os

FORTUNE = "Nobody is behind; the race was never yours to run."


def validate(text):
    """Mirror the bounty gate: 1-80 chars, UTF-8, not only whitespace."""
    if not isinstance(text, str):
        return False
    if not (1 <= len(text) <= 80):
        return False
    if not text.strip():
        return False
    text.encode("utf-8")
    return True


def main():
    if not validate(FORTUNE):
        raise ValueError("fortune fails the bounty gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORTUNE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != FORTUNE:
            raise ValueError("entry.txt does not match the fortune")


if __name__ == "__main__":
    main()
