"""Taste of Home: one line, one trick. Writes the champion entry text."""
import os

TEXT = (
    "Chicken noodle soup tastes like home with one bay leaf bruised between "
    "your palms first — steam fogs the window, and Dad insists the gold "
    "spoon heals everything."
)
assert 1 <= len(TEXT) <= 200 and TEXT.strip()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
