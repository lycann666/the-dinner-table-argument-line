#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun entry.

Writes one sharp, funny sentence stating an unpopular food opinion to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (fallback ``/output/entry.txt``).

Deterministic, dependency-free, no network, no randomness. The output is a
single line of plain UTF-8 text with no trailing newline.
"""

import os

ENTRY = "Soup is not a meal; it is a drink with ambitions, and serving it for dinner is just postponing real food."

# Kit contract (RULES.txt, "The gate"): /output/entry.txt must be UTF-8
# text of 1 to 180 characters, not only white space. A violation fails
# hard here at run time instead of silently shipping an invalid entry.
MIN_CHARS = 1
MAX_CHARS = 180


def check_entry(entry: str) -> None:
    if not (MIN_CHARS <= len(entry) <= MAX_CHARS):
        raise SystemExit(
            f"entry is {len(entry)} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} contract"
        )
    if not entry.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must be a single line")


def main() -> None:
    check_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
