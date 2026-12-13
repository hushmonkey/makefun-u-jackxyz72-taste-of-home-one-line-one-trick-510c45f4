import os

ENTRY = "Mashed potatoes taste like home with warm milk and a splash of pickle brine whisked in — silky and steamy, tangy enough that Uncle Ray licks the spoon and forgets to hunt for the gravy boat."
TEXT = ENTRY + "\n"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
