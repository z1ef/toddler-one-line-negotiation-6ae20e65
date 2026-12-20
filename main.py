import os

LINE = "Okay, ONE more story — I picked the longest book and I'm turning every page super, super slow."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
