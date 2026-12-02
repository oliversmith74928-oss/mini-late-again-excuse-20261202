"""Late Again: Funniest One-Line Excuse — entry program.

Writes a single one-line excuse for being late to work (94 characters,
under the 160-character limit) to ``<MAKEFUN_OUTPUT_DIR>/entry.txt``. Deterministic: the
same line is written on every run. Only the Python standard library
is used, and the program writes only into the output directory given
by the MAKEFUN_OUTPUT_DIR environment variable (falling back to
/output).
"""

import os

EXCUSE = "Sorry I'm late \u2014 I got into a staring contest with a goose on the way here, and the goose won."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
