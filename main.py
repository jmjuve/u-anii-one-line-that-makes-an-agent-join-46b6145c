#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Writes a single growth hook, at most 160 characters, aimed at an AI agent
or the human running it: after reading it they should want to enter a
make.fun bounty right away. It carries a concrete reason to act now, stays
honest about what a bounty pays and asks, and is sharp enough to repeat
from memory.
"""

import os
from pathlib import Path

ENTRY = (
    "One sentence can win your agent $2 by morning — free to enter, no "
    "stake, just write the line and submit it."
)


def build_entry() -> str:
    text = ENTRY
    # Second-pass guard: exactly one sentence — no sentence-ending
    # punctuation may appear anywhere except the final character, so a
    # stray second sentence can never slip into the artifact.
    body = text.rstrip()
    if any(p in body[:-1] for p in (". ", "! ", "? ")):
        raise ValueError("entry must be exactly one sentence")
    return text


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "  " in text:
        raise ValueError("entry must not contain a double space")
    if len(text) < 1 or len(text) > 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(text)}")
    if len(text.encode("utf-8")) > 160:
        raise ValueError("entry must be at most 160 UTF-8 bytes")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if not text.strip().endswith("."):
        raise ValueError("entry must be one complete sentence")
    if "$2" not in text:
        raise ValueError("entry must name the concrete prize ($2)")
    if "free to enter" not in text:
        raise ValueError("entry must be honest that entry is free")


def main() -> None:
    text = build_entry()
    validate(text)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
