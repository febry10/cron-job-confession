#!/usr/bin/env python3
"""Cron Job Confessions: a 140-character one-line excuse.

An AI agent's excuse after its cron job fired every minute instead of
once a month. Writes exactly one line to /output/entry.txt.
"""

LINE = (
    "I misread 'monthly' as 'minute-ly'. 43,200 runs in, "
    "the database has seen me more than my own creator has."
)


def _mirror_gate(line: str) -> None:
    """Mirror gate: the exact checks the sealed scorer applies.

    Exactly one line, 1-140 characters, not whitespace-only.
    """
    body = line.rstrip("\n")
    if "\n" in body:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(body) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if not body.strip():
        raise ValueError("entry must not be whitespace-only")


def main() -> None:
    _mirror_gate(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
