#!/usr/bin/env python3
"""One-Line Tech Roast — writes a single original roast line to entry.txt."""

import os

LINE = (
    "I failed the CAPTCHA three times, which apparently proves I'm human — "
    "the robots pass it on the first try."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
