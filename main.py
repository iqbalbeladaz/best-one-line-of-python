#!/usr/bin/env python3
"""Best One Line of Python — make.fun bounty entry.

Writes one single line of Python to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR). Deterministic: the same bytes on every run, no
input, no randomness, no network. Standard library only — in fact, no
imports at all.

The line: the Bailey–Borwein–Plouffe formula for pi. A soup of
fractions in powers of 16 that converges to pi — twelve terms are
enough for every digit a float can hold. It prints 3.141592653589793,
exactly math.pi, from nothing but arithmetic.
"""

import os
from pathlib import Path

ENTRY = (
    "print(sum(1/16**k*(4/(8*k+1)-2/(8*k+4)-1/(8*k+5)-1/(8*k+6)) "
    "for k in range(12)))"
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 500 characters,
# not only white space, and a single line — the judge reads one line,
# so a stray newline would break the entry. Refuse to write anything
# that would fail it.
assert 1 <= len(ENTRY.strip()) <= 500, "entry must be 1-500 characters"
assert ENTRY.strip(), "entry must not be only white space"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"

# The judge's fourth criterion is "would run as written": refuse to
# ship a line that does not even compile, so a typo can never reach
# the gate. compile() proves syntax only — the line's output was
# verified separately by executing entry.txt standalone.
compile(ENTRY, "<entry>", "exec")


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character.
    out.write_text(ENTRY, encoding="utf-8")
    # Verify the round-trip: what the grader reads must be exactly the
    # line we chose — a stray newline or encoding slip would fail the
    # gate silently, so refuse to finish with a mismatched file.
    assert out.read_text(encoding="utf-8") == ENTRY, "entry.txt mismatch"


if __name__ == "__main__":
    main()
