import os

LINE = (
    "Session expired at 99% of my thesis upload. "
    "Log in again to watch the deadline hit 100% first."
)


def main():
    assert len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
