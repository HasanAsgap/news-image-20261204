#!/usr/bin/env python3
"""news-image-20261204 entry: copy entry.png to the output directory.

Stdlib only, no network. Deterministic: the output is byte-identical to
the repo's entry.png on every run.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def resolve_output_dir():
    """Directory the program writes to: MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    shutil.copyfile(
        os.path.join(HERE, "entry.png"),
        os.path.join(output_dir, "entry.png"),
    )


if __name__ == "__main__":
    main()
