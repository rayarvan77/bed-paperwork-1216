"""The bed speaks — one excuse line written to /output/entry.txt."""

import os

LINE = (
    "I'm not trapping you — I'm enforcing the five more minutes you "
    "negotiated at midnight, the pillow filed it in triplicate under "
    "your head, and you spent eight hours warming me up just to "
    "abandon a heated argument?"
)


LIMIT = 280  # gate: 1-280 characters, exactly one line


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
