"""Taste of Home entry: write one home recipe line to entry.txt."""

import os
import sys

LINE = (
    "Grandma's apple crumble: rub cold butter into cinnamon oats "
    "till pea-sized, bake till dark juices bubble thick as jam "
    "under a shattering crust; she tastes a corner first, "
    "'checking for poison'."
)


def output_dir():
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    # Gate self-check: one line, 1-200 characters including the newline.
    assert "\n" not in LINE and LINE.strip()
    assert 1 <= len(LINE) + 1 <= 200, len(LINE)
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
