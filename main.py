#!/usr/bin/env python3
"""The funniest one-line text from a cat at 3 A.M.

Writes exactly one line of text to entry.txt inside the output
directory: $MAKEFUN_OUTPUT_DIR when that variable is set, otherwise
/output. Standard library only, deterministic output.
"""

import os

# The 3 A.M. dispatch itself: an urgent wake-up, a confession with a
# missing detail, and the whole mess reframed as a public service.
CAT_TEXT = (
    "wake up. i threw up in one of your shoes and forget which one. "
    "consider this your early warning system."
)


def output_path():
    """Where entry.txt belongs for this run."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # One line, UTF-8, with a trailing newline so the file is a
    # well-formed single line of text.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(CAT_TEXT + "\n")


if __name__ == "__main__":
    main()
