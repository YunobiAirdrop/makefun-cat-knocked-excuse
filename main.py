import os

LINE = (
    "Tom, at 4:03 a.m. Gerald had stared at me unblinking for 2 years "
    "from that $48 bowl, so I knocked the whole thing over; he landed "
    "in your soup pot unharmed, your rug took the other 3 gallons, "
    "and after 730 days he finally blinked."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
