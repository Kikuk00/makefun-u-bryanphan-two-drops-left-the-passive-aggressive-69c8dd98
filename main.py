import os

ENTRY = (
    "Thank you for the two drops left in the pot — a lovely museum exhibit: "
    "we can all admire the coffee, smell it, and never actually drink any."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
