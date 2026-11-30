#!/usr/bin/env python3
"""Write one Solana one-liner to /output/entry.txt.

The entry is a single original line of copy pitching Solana to someone
who has never used the network. The grader runs this program twice and
both runs must produce identical output, so the text is fixed, not
generated.
"""

import os
from pathlib import Path

LINE = "On Solana, sending money is faster than sending a text: under a second, less than a penny, anywhere on Earth."
# Why this line: it names what Solana does well (sub-second settlement for
# less than a penny) in plain words, with a surprising comparison a
# non-crypto reader can feel -- sending money beating sending a text. The
# parallel "sending money / sending a text" makes it repeatable to a
# friend, and the colon closes with a three-beat list. No coin, no price,
# no promised return: the pitch is the network itself.


def main() -> None:
    # The gate needs 1-200 characters of non-blank UTF-8 text; fail loudly
    # instead of writing an entry the sealed scorer would reject.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError(f"line is {len(LINE)} characters, outside the 1-200 gate")
    if "\n" in LINE:
        raise ValueError("line must be a single line")
    # The harness may point the output elsewhere; default to /output.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
