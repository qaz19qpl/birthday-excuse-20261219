"""Write one funny excuse for forgetting a birthday."""

import os


EXCUSE = (
    "Sorry, I didn't forget your birthday — I set the reminder for next "
    "year, so technically I'm not late, I'm just catastrophically early "
    "with terrible admin."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
