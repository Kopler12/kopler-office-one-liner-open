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


def _sanity_check(text: str) -> str:
    # My own guard rail: refuse to ship anything that would fail
    # the gate, so a stray edit can never turn the entry blank
    # or push it past the character ceiling.
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry collapsed to whitespace only")
    if len(text) > 280:
        raise ValueError("entry grew beyond the allowed length")
    return text


def main() -> None:
    # The joke lands because the cure is the disease: help that
    # arrives as another tracked, after-hours obligation.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    payload = _sanity_check(JOKE)
    OUTPUT_PATH.write_text(payload, encoding="utf-8")
    # Read the file back once so a truncated write is caught here
    # instead of quietly reaching the scorer as a broken entry.
    on_disk = OUTPUT_PATH.read_text(encoding="utf-8")
    if on_disk != payload:
        raise IOError("written entry does not match the intended text")


if __name__ == "__main__":
    main()
