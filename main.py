"""One Line, Real Laughs: Life with AI entry: one line, written deterministically.

Standard library only, no network. Writes the single line
(at most 140 characters) to /output/entry.txt.
"""

import os

LINE = "My AI assistant knows my coffee order, my deadlines and my excuses — it's basically my mum with a search bar."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
