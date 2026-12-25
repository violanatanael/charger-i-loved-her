"""Last words from a phone at one percent.

The whole entry is one line: a dying phone spends its final breath on
its charger, its screenshots, and a goodbye it plans to deny tomorrow.
"""

import os

LINE = (
    "At 1%, tell my charger I loved her, delete my 4,000 screenshots, "
    "and if I wake up, we'll pretend this goodbye never happened."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)
    # The grader reads the output as another user, so keep it world-readable.
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
