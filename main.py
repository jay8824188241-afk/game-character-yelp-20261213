#!/usr/bin/env python3
"""A knight files a customer review of the hands on the controller."""

import sys
from pathlib import Path

# Draft review, kept as separate beats so each joke can be tuned alone:
# the verdict, the habit, and the sting in the tail.
VERDICT = "★☆☆☆☆"
HABIT = "Would not die for again: he respawned me into the same skeleton ambush 47 times, blamed 'input lag,' called it 'learning the fight.'"
STING = "Sir, the skeletons learned it too. — Your Knight"

GATE_LIMIT = 199


def compose_review() -> str:
    """Assemble the one-line review and check it against the gate."""
    line = f"{VERDICT} {HABIT} {STING}"
    if "\n" in line or "\r" in line:
        raise ValueError("review must stay on one line")
    if not line.strip():
        raise ValueError("review must not be blank")
    if len(line) > GATE_LIMIT:
        raise ValueError(f"review is {len(line)} chars, gate is {GATE_LIMIT}")
    return line


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(compose_review(), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
