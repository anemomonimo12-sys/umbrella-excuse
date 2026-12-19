"""Write one funny line: the umbrella's excuse for vanishing in the rain."""

import os

# The umbrella resigns rather than disappears: ribs and sick days are its
# working conditions, and the punchline is saved for the end of the line.
OPENING = "I didn't vanish, I quit: eight ribs, zero sick days, "
CLOSING = (
    "left dripping in a taxi once too often — "
    "and you only ever want me when you're already wet."
)


def main() -> None:
    line = OPENING + CLOSING
    assert 1 <= len(line) <= 280
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
