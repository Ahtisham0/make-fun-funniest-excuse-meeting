#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes one original, razor-sharp excuse line (at most 200 characters)
for skipping a pointless work meeting to /output/entry.txt.

Stdlib only, no network, deterministic: the same line every run.
"""
import os

# The excuse: the twist is that the "new" meeting is the same pointless
# one the speaker has already endured four times under different names.
# Relatable, office-true, and a fresh angle (no wifi, no cat, no dentist).
EXCUSE = (
    "Sorry, I can't make it \u2014 I've already sat through this exact "
    "meeting four times this month, just under different names."
)


def main():
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 200, f"excuse is {len(text)} chars, must be 1-200"
    assert text.strip(), "excuse must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
