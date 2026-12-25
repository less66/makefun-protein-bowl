import os

LINE = (
    "200g Greek yogurt, a scoop of whey, frozen blueberries, crushed walnuts, "
    "honey zigzag: tastes like cheesecake that lifts, 45g protein, four minutes."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
