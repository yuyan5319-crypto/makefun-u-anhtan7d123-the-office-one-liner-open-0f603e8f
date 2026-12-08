#!/usr/bin/env python3
"""The Office One-Liner Open entry.

Writes one short joke about office life to /output/entry.txt
(MAKEFUN_OUTPUT_DIR outside the grader's container).
"""

import os

JOKE = (
    "The printer jammed on page 1 of 214, so Karen printed the error "
    "message 213 times to prove it wasn't her fault."
)


def main() -> None:
    # The entry must be exactly one non-empty line.
    if not JOKE.strip():
        raise ValueError("main.py: joke is empty")
    if "\n" in JOKE.strip():
        raise ValueError("main.py: joke must be a single line")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    # Verify the hand-in actually landed before reporting success.
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        raise RuntimeError(f"main.py: entry.txt is missing or empty at {path}")
    print(f"wrote {path} ({len(JOKE)} chars)")


if __name__ == "__main__":
    main()
