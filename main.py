import os

ENTRY = "last 3%. you ignored 41 messages from your mum to watch a man restore a rusty axe. he finished. you didn't."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
