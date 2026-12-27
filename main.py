#!/usr/bin/env python3
"""One polite rule for a shared office microwave.

The grader runs this program and reads /output/entry.txt. The file
must hold one UTF-8 line of at most 160 characters.
"""

import os

# The rule, in two halves. Joining them at import time yields the
# exact entry line; splitting them keeps each half short enough to
# review against the character gate by eye.
_HEAD = (
    "Please, if you heat up yesterday's leftovers, do kindly ensure "
    "they are yours. "
)
_TAIL = (
    "The tuna that appeared on Thursday belonged to no one and "
    "haunts us still."
)
ENTRY_LINE = _HEAD + _TAIL


def resolve_output_file() -> str:
    """Return the entry path, honouring MAKEFUN_OUTPUT_DIR if set."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def emit_entry() -> None:
    """Write the entry line followed by one trailing newline."""
    with open(resolve_output_file(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")


# Entry point: emit the rule exactly as written above, nothing more.
if __name__ == "__main__":
    emit_entry()  # deterministic; no network, no randomness
