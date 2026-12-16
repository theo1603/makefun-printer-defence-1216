import os

LINE = (
    "I jammed five minutes before the deadline because the file was "
    "called final_FINAL_v9, and somebody had to stop pretending."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
