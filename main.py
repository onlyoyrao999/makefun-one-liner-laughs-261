import os

LINE = "My fridge hums all night like it knows a secret, and honestly, the leftovers in there are keeping several."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
