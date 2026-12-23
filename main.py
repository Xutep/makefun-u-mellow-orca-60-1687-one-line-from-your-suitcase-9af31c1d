"""Write the suitcase's one line after the trip."""

import os

LINE = (
    "You dragged me over three airport floors, sat on me to zip in "
    "souvenirs nobody asked for, then left me unopened by the door for a week."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
