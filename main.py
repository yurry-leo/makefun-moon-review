#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes one line (at most 140 characters) in the voice of the Moon,
reviewing Earth after four billion years, to /output/entry.txt --
the file the make.fun gate checks. Stdin is not read and stdout is
not the entry; the file is the whole deliverable.
"""

import os
import sys

# The review, revised from a first draft that ended "never came back".
# Concrete Moon-specific beats in sequence: the tides it pulls, Earth's
# lights blinking on, the species that looked back and left footprints.
# Two wording choices carry the sting: the present perfect "I've pulled"
# says the Moon is *still* doing the work, and "ghosted me for half a
# century" turns the post-Apollo absence into a dating slight -- funny
# on the surface, quietly devastating underneath. 124 characters, so
# the file stays within the 140-character gate even counting the
# trailing newline.
LINE = (
    "I've pulled your tides for four billion years; you lit up, looked "
    "back, left footprints, then ghosted me for half a century."
)


def output_path() -> str:
    """Where the entry goes: /output/entry.txt.

    MAKEFUN_OUTPUT_DIR overrides the directory for local tests only;
    grading runs with no override and gets /output/entry.txt.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    # Guard the gate locally: one line, 1-140 characters including the
    # trailing newline, never only whitespace, no links or lists.
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) + 1 <= 140, (
        f"entry plus newline is {len(line) + 1} chars, gate allows 1-140"
    )
    assert "http" not in line, "entry must not contain a link"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
