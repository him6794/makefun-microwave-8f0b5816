#!/usr/bin/env python3
"""One polite rule to tape onto a shared office microwave.
Gate: UTF-8 text of 1 to 160 characters, not only whitespace, one line.
"""
import os

_OUT_NAME = "entry.txt"

LINE = (
    "Please, if you heat up yesterday's leftovers, do kindly ensure they are "
    "yours. The tuna that appeared on Thursday belonged to no one and haunts "
    "us still."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, _OUT_NAME), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
