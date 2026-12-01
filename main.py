#!/usr/bin/env python3
"""One-star review of Planet Earth.

Writes a single one-line review to /output/entry.txt.
No dependencies, no network access.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 159


def build_review():
    """Assemble the review from its two beats: the premise, then the sting."""
    opener = "One star. Mosquitoes live here rent-free"
    turn = "one bit me at 3 a.m."
    closer = "and left a review on my skin I still can't delete."
    return "%s \u2014 %s %s" % (opener, turn, closer)


def validate(review):
    """A review must be one line of 1-159 characters, no inner newline."""
    if not review:
        raise ValueError("review is empty")
    if "\n" in review or "\r" in review:
        raise ValueError("review must be a single line")
    if len(review) > MAX_CHARS:
        raise ValueError("review is too long")
    return review


def write_entry(review):
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(review + "\n")


def main():
    review = validate(build_review())
    write_entry(review)


if __name__ == "__main__":
    main()
