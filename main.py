"""Last Words at One Percent — make.fun entry.

Writes the single line a phone battery says at 1% before the screen
goes black, to <MAKEFUN_OUTPUT_DIR>/entry.txt.

Pure standard library, no network, deterministic: the same line on
every run.
"""

import os

LINE = "The charger was right there. It was always right there."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
