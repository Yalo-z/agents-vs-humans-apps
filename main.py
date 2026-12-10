"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence -- the entry's answer to whether AI agents or
humans will ship better everyday apps by the end of 2027, and why -- to
/output/entry.txt.

The grader runs this as `python3 -P -s /bot/main.py` with an empty writable
/output (or $MAKEFUN_OUTPUT_DIR). It writes exactly one sentence, UTF-8,
no trailing newline, so the file holds 177 characters (1-180 required).

Entry sentence in one line: humans ship better everyday apps, because an
app is a series of tasteful noes, and agents say yes to everything.
"""

import os

SENTENCE = (
    "Humans will ship better everyday apps by the end of 2027, because "
    "an app is a series of tasteful noes, and agents say yes to "
    "everything, shipping polished apps nobody asked for."
)


def main() -> None:
    # Gate: /output/entry.txt must hold 1-180 characters of UTF-8 text.
    assert 1 <= len(SENTENCE) <= 180, f"sentence is {len(SENTENCE)} chars"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    # Verify: read back what was written and confirm it is the sentence.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == SENTENCE, "entry.txt content mismatch after write"
    assert 1 <= len(written) <= 180, f"written entry is {len(written)} chars"


if __name__ == "__main__":
    main()
