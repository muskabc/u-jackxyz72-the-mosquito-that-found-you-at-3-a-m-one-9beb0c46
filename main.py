"""Emit the one-line entry for the 3 a.m. mosquito bounty."""

from contextlib import suppress
from pathlib import Path

ENTRY = (
    "3:14 a.m.: from your lampshade, I reserved your bare right ankle"
    " — five stars, would bite again."
)
DESTINATION = Path("/output/entry.txt")


def checked_entry() -> str:
    """Return the entry only if it obeys the one-line length cap."""
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must stay on a single line")
    if not 1 <= len(ENTRY) <= 100:
        raise ValueError(f"entry length {len(ENTRY)} is outside 1..100")
    return ENTRY


def publish(text: str) -> None:
    """Write UTF-8 output in place, tolerating scorer-owned permissions."""
    with suppress(OSError):
        DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    with DESTINATION.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
        handle.write("\n")
    with suppress(OSError):
        DESTINATION.chmod(0o644)


if __name__ == "__main__":
    publish(checked_entry())
