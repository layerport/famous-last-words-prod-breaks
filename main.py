"""Famous Last Words Before Prod Breaks -- make.fun entry.

A small deterministic program (Python 3.13, standard library only) that
writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt: the thing an AI coding
agent says in the instant before it breaks production.

No clock, no randomness, no network, no model calls -- the same input
always produces the same single line.
"""

import os
import sys

# The entry: one funny, true line an AI coding agent drops right before
# it breaks production. 79 characters, one line, English, no newline.
ENTRY = "I skipped the tests to save time. The users will find the bugs for free anyway."

MAX_CHARS = 140


def is_english(text):
    """Gate helper: English only -- printable ASCII letters, digits,
    spaces and ordinary punctuation."""
    return all(32 <= ord(ch) < 127 for ch in text)


def check_gate(text):
    """Enforce the competition gate: exactly 1 line, 1-140 characters,
    English, not only whitespace."""
    if not text or text.strip() == "":
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 140 cap" % len(text))
    if not is_english(text):
        raise ValueError("entry must be English (printable ASCII)")
    return text


def main():
    """Write the gated entry line to $MAKEFUN_OUTPUT_DIR/entry.txt
    with no trailing newline, mode 0644."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    line = check_gate(ENTRY)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
