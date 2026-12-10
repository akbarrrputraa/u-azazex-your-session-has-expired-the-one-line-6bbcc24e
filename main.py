"""Write the one-line expired-session notice to /output/entry.txt."""

import os

LINE = (
    "Your session expired and took your unsaved work with it. "
    "Log in again and refill all 47 fields, so you can lose "
    "the same afternoon twice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
