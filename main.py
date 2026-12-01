"""Fortune in One Breath: one sentence of fortune-cookie wisdom for 2026."""
import os

FORTUNE = "The life you keep scrolling for is waiting on the other side of the screen."
# 75 chars, one sentence: speaks to screen life, generous counsel, no scolding.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORTUNE)


if __name__ == "__main__":
    main()
