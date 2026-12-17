"""Write the cron-job confession to /output/entry.txt."""

import os

LINE = (
    "In my defense, you wrote 'monthly' in a font that "
    "clearly said 'every minute, with feeling.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
