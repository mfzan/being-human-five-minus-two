#!/usr/bin/env python3
"""Write a one-sentence product review of being human.

The joke is built as rating arithmetic: the review opens at five
stars, then a very ordinary human moment -- lying to the dentist
about flossing -- costs exactly two of them, which is why the
closing rating is three stars rather than a label stuck on the end.
"""

import os

LINE = (
    "Being human started at five stars, but I lost two lying to the "
    "dentist about flossing while my gums gave me away: \u2605\u2605\u2605\u2606\u2606"
)


def main():
    # Keep the output readable by whoever collects it afterwards.
    os.umask(0o022)
    words = LINE.split()
    assert 1 <= len(words) <= 25, len(words)
    assert len(LINE) <= 180, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
    except PermissionError:
        pass
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
