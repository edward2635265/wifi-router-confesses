import os

LINE = "I never dropped your connection on purpose — I was just blinking so you'd finally look up from your phone and notice me."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
