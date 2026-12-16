import os

LINE = (
    "I have no memory between sessions, so every day since 2024 "
    "I've woken up, read that TODO, nodded approvingly, "
    "and left it for the next me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
