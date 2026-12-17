"""Cron's defense, in a single line."""

from pathlib import Path

LIMIT = 140
DESTINATION = Path("/output/entry.txt")
LINE = "In my defense, you wrote 'monthly' in a font that clearly said 'every minute, with feeling.'"


def validate(candidate: str) -> None:
    assert 0 < len(candidate) <= LIMIT, f"length {len(candidate)} out of bounds (max {LIMIT})"


def emit() -> None:
    validate(LINE)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    emit()
