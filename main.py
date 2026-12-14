import os

ENTRY = (
    "I dreamed I clocked in by snoring, worked a full shift "
    "till five, and clocked out; waking was unpaid overtime."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
