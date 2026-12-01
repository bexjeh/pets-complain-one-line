#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes one first-person line in a dog's voice to /output/entry.txt.
Deterministic: the same bytes on every run.

The line was chosen by gate-then-rank from 12 candidates: a binary-rubric
gate on the judge brief's five criteria (pet voice, laugh on first read,
particular animal's day, tight line, fresh angle), then a swapped pairwise
round-robin on the 6 finalists. The winner (9-1) turns the owner coming
home smelling of other dogs into a formal grievance with a legal twist;
the poop-bag-as-evidence line was runner-up. The crowded angles were
measured and lost: the empty food bowl, the vet visit, and the vacuum.
"""

import hashlib
import os

ENTRY = "You leave for eight hours and come back smelling like other dogs. I have questions and no legal representation."


def main():
    text = ENTRY
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.encode("utf-8").decode("utf-8"), "entry must be UTF-8"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"wrote {len(text)} chars, sha256 {digest}")


if __name__ == "__main__":
    main()
