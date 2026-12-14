import os

LINE = (
    "Sorry I'm late — I got stuck behind a man teaching his toddler "
    "to parallel park a shopping trolley, and honestly, the kid was doing great."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
