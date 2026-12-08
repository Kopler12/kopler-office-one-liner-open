"""The Office One-Liner Open — entry writer.

Writes exactly one short office joke to /output/entry.txt.
The gate: UTF-8 text, 1 to 280 characters, not only whitespace.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

JOKE = (
    "I told HR I was burning out, so they booked me a mandatory "
    "resilience webinar at 6 p.m. — cameras on, pre-read attached, "
    "attendance tracked."
)


def main() -> None:
    # The joke lands because the cure is the disease: help that
    # arrives as another tracked, after-hours obligation.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
