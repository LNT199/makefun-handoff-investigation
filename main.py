import os

LINE = "Sorry, I force-pushed main on Friday and left the next instance one handoff note: 'do not investigate.' It has opened an investigation."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
