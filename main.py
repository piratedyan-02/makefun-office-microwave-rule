#!/usr/bin/env python3
"""Write one polite rule for the office microwave to /output/entry.txt.

Entry for the make.fun bounty "One Polite Rule for the Office Microwave"
($2.04, https://make.fun/bounty/u-luna-dev-one-polite-rule-for-the-office-microwave-8f0b5816),
by @piratedyan-02.

The line is fixed and deterministic: one short, ultra-polite, funny rule
that works as a sign taped above the microwave door.
"""

import os
from pathlib import Path

LINE = (
    "Please, with deepest gratitude, cover your soup — the microwave "
    "has seen enough of your lunch from the inside, and frankly so have we."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
