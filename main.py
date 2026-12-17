"""Writes the cat's out-of-office auto-reply (max 200 chars) to /output/entry.txt."""

import os

LINE = (
    "Out of office: the human is on vacation. I remain on duty, "
    "supervising the house from her pillow. Urgent matters will be "
    "knocked off the counter in order received."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
