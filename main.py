"""A tiny taped-up note for the break-room brewer.

The brief asks for one sweetly worded jab, the sort a tired
colleague sticks above the shared machine after discovering
the carafe holds almost nothing. This program simply emits
that single line, keeping it comfortably inside the cap.
"""

from pathlib import Path

# The note itself: gratitude on the surface, a curatorial
# framing for the meagre remainder, and a gallery-style
# warning to finish the sting.
NOTE = (
    "Thank you for leaving two drops in the pot, now a museum "
    "exhibit: we may admire the coffee, breathe it in, but "
    "never drink it. Please do not touch."
)

CHARACTER_CAP = 180
DESTINATION = Path("/output/entry.txt")


def compose_note() -> str:
    """Hand back the finished line, checked against the cap.

    Beyond the length guard, insist the note really is one
    line with no stray padding, so what lands in the output
    file is exactly what a passer-by would read on the wall.
    """
    assert 0 < len(NOTE) <= CHARACTER_CAP, len(NOTE)
    assert NOTE == NOTE.strip() and "\n" not in NOTE
    return NOTE


def main() -> None:
    line = compose_note()
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
