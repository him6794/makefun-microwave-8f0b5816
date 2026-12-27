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


def _rule_problem(text: str, ceiling: int) -> str | None:
    """Explain the gate failure for text, or None when text is fine."""
    if "\n" in text:
        return "newlines sneak in, so it is not one line"
    if not text.strip():
        return "nothing but blank space"
    if len(text) > ceiling:
        return f"{len(text)} characters, {len(text) - ceiling} over the ceiling"
    return None


# For a human eyeballing the gate, never for the emitted file.
def _rule_report(text: str, ceiling: int) -> dict[str, object]:
    """Report how text measures up against the gate, field by field."""
    return {
        "size": len(text),
        "ceiling": ceiling,
        "headroom": ceiling - len(text),
        "single": "\n" not in text,
        "meaningful": bool(text.strip()),
        "fits": len(text) <= ceiling,
        "issue": _rule_problem(text, ceiling),
    }


def _check_rule() -> None:
    """Stop before writing if the joined rule breaks the gate."""
    issue = _rule_report(ENTRY_LINE, 160)["issue"]
    if issue is not None:
        raise ValueError(f"rule must be one non-blank line of at most 160 characters: {issue}")


def emit_entry() -> None:
    """Write the entry line followed by one trailing newline."""
    _check_rule()
    with open(resolve_output_file(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")


# Entry point: emit the rule exactly as written above, nothing more.
if __name__ == "__main__":
    emit_entry()  # deterministic; no network, no randomness
