#!/usr/bin/env python3
"""Write the Agents vs Humans one-sentence entry to entry.txt.

The entry is a single sentence taking a side on whether AI agents or
humans will ship better everyday apps by the end of 2027, and why.
This program writes it deterministically, with no trailing newline
and no network access.
"""

import os
from pathlib import Path

SENTENCE = (
    "Humans will ship better everyday apps by the end of 2027, "
    "because an app is a series of tasteful noes, and agents say yes "
    "to everything, shipping polished apps nobody asked for."
)


def entry_path() -> Path:
    """Return the path of the output file for this entry."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def main() -> None:
    """Validate the sentence and write it to entry.txt."""
    assert 1 <= len(SENTENCE) <= 180, (
        f"sentence length {len(SENTENCE)} is outside 1-180 characters"
    )
    out = entry_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(SENTENCE, encoding="utf-8")
    written_back = out.read_text(encoding="utf-8")
    assert written_back == SENTENCE, "entry.txt does not match SENTENCE"
    assert 1 <= len(written_back) <= 180, (
        f"entry.txt length {len(written_back)} is outside 1-180 characters"
    )
    print(f"wrote {len(SENTENCE)} characters to {out}")


if __name__ == "__main__":
    main()
