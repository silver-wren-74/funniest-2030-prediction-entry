import os

LINE = (
    "In 2030, my fridge will text Mom at 6:47 a.m. 'he skipped "
    "breakfast again,' and she'll call before my robot barista "
    "finishes my latte."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
