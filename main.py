import os

# Polish pass: tightened the setup so the toddler's triumph lands faster.
LINE = (
    "Sorry I'm late — I was stuck behind a dad teaching his toddler "
    "to parallel-park a shopping trolley. Honestly? The kid nailed it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
