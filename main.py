#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the apology to /output/entry.txt (stdlib only).

Joke strategy: the apology is a classic non-apology. The cat concedes
the spilled coffee, then immediately reframes it as the human's fault
for putting a drink on the cat's bed — the warm keyboard. The humour
lands because every beat stays in the cat's voice: zero remorse,
total entitlement, and a landlord's confidence about a rectangle it
did not buy. One sentence keeps the whole excuse in a single breath,
so the punchline (the mattress line) hits before the reader can argue.
"""
import os

LINE = "I'm sorry I knocked your coffee onto the keyboard, but I had already claimed that warm rectangle as my bed, and you were the one who put a drink on my mattress."

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Check the entry is exactly one sentence inside the 1-200 char gate."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} chars, gate needs 1-200")
    if "\n" in line:
        raise ValueError("line must not contain a newline")
    if not line.endswith("."):
        raise ValueError("line must end with a single full stop")
    if line.count(".") != 1:
        raise ValueError("line must be exactly one sentence (one full stop)")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
