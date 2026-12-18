"""One Line: The Fridge at Midnight — writes the entry line to /output/entry.txt."""

import os

LINE = (
    "At midnight, I opened the fridge and the condiments looked up like "
    "coworkers hearing “quick question” at 4:59 on a Friday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
