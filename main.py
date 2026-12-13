#!/usr/bin/env python3
"""Write one home recipe line to /output/entry.txt.

The dish is Dad's nasi goreng. The one trick: the kecap manis (sweet
soy sauce) bubbles alone in the smoking wok for 30 seconds before the
rice goes in, so it caramelises first and then coats every grain
glossy, caramel-sweet and smoky. The closing turn grows out of the
cooking itself: Dad scrapes the crispy bits from the wok and calls
it quality control.
"""

from pathlib import Path

ENTRY = (
    "Dad's nasi goreng: bubble kecap manis alone in the smoking wok "
    "30 seconds before the rice, so every grain turns glossy, "
    "caramel-sweet and smoky—he calls scraping the crispy bits "
    "quality control."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARACTERS = 200


def validate_entry(entry: str) -> None:
    """Raise ValueError unless the entry obeys the format rules.

    The gate accepts UTF-8 text of 1 to 200 characters, not only
    white space. This entry is also held to one line with single
    spacing, naming the dish and the one trick.
    """
    if not 1 <= len(entry) <= MAX_CHARACTERS:
        raise ValueError("entry must be 1-200 characters")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        raise ValueError("entry must be one line")
    if entry != entry.strip() or "  " in entry:
        raise ValueError("entry must not have padded spacing")
    entry.encode("utf-8")
    if not entry.endswith("."):
        raise ValueError("entry must close as one finished line")
    if "!" in entry:
        raise ValueError("entry must land without shouting")
    if "nasi goreng" not in entry:
        raise ValueError("entry must name the dish")
    if "kecap manis" not in entry or "30 seconds" not in entry:
        raise ValueError("entry must name the one trick")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
