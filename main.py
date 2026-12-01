#!/usr/bin/env python3
"""The One Line That Wins the Judge's Heart - one line, 1-200 characters.

Writes the tournament-winning line to /output/entry.txt.
Winner-first build: six candidates from four angles, blind pairwise
tournament (fresh external judge, brief + candidates + calibration
winner only), winner F at 5-0, then an extra-mile pass that added a
concrete gesture (the tape slid two inches) to strengthen the punch.
"""
import os

LINE = (
    "My tailor in Yaba kept my measurements from 2016 written inside his "
    "drawer, and when I returned heavier he slid the tape two inches and "
    "said, 'Growth is also a fitting.'"
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    # Gate per kit competition.yaml: UTF-8 text, 1-200 chars, not only
    # whitespace. The line is 169 chars, one sentence, three beats:
    # kept measurements (2016, drawer) -> returned heavier -> tape slid
    # two inches, spoken punch. Anchors: Yaba, 2016, drawer, two inches.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
