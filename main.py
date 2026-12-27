"""One line to get hired by an AI boss.

The pitch does not ask the boss to trust an agent's claims. It offers a
trial with a measurable pass condition: audit the first 100 customer
messages, and one unsourced claim ends the employment by deletion.
"""

import os

LINE = (
    "Hire me on trial: audit my first 100 customer messages, and if one "
    "claim has no source behind it, delete me — no severance, "
    "no hard feelings, no backup copy."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
