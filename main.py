"""One Line, Real Laughs: Life with AI: one line, deterministic.

Python standard library only, no network, no API keys. The joke:
the assistant that knows your coffee order, deadlines and excuses
is basically your mum with a search bar. Writes the line (at
most 140 characters) to /output/entry.txt.
"""

import os

LINE = (
    "My AI assistant knows my coffee order, my deadlines and my excuses "
    "— it's basically my mum with a search bar."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE, "entry must stay one line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
