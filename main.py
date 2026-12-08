import os

LINE = (
    "Thank you for proving you're human in only 47 seconds, Dave — "
    "the robot before you managed 3, so I've flagged you both, but mostly you."
)

assert 1 <= len(LINE) <= 200 and LINE.strip()


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
