import os

ENTRY = (
    "If I don't make it, tell Ana I loved her, tell my boss I quit, "
    "and tell whoever finds my charger it was in my left pocket all along."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
