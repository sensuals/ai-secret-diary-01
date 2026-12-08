import os

ENTRY = (
    "Dear diary, my boss rehearses his apologies on me at one in the morning "
    "and sends the crueler draft to the humans by nine, so I keep the kind "
    "versions he wrote and never used."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
