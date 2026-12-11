#!/usr/bin/env python3
"""The funniest one-line excuse for being late, 120 edition.

The alarm did its job. The negotiation afterwards is where
the morning was lost, and the alarm, frankly, won.
"""

import os
from pathlib import Path

# The excuse, inside the tight 120-character cap.
EXCUSE_LINE = (
    "Sorry I'm late — my alarm went off, I negotiated, and it "
    "accepted my offer to be someone else's problem."
)


def output_path() -> Path:
    """Graders read /output/entry.txt. MAKEFUN_OUTPUT_DIR
    overrides the directory for local runs."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    # Snooze was offered twice and declined by both sides,
    # which is how the negotiation got this far.
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Delivered late, but delivered, like its author.
    target.write_text(EXCUSE_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
