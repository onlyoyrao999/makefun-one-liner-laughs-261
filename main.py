import os

ENTRY = "I told my suitcase there would be no vacation this year, and now I'm dealing with emotional baggage."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
