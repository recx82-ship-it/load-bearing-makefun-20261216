import os

LINE = (
    "I meant to delete the temporary fix after one deploy, but clients "
    "shipped against its bug, tests assert it, and support documents it "
    "— production didn't keep it; it grew around it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
