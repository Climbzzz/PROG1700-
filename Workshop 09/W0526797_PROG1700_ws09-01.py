import os
import csv

def read_txt(filename: str) -> str:
    """Reads a TXT file and returns its contents as a string."""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"TXT file not found: {filename}")
        return ""

def main():
    print("TXT & CSV Reader/Writer\n")

    while True:
        print("Enter Password:")

        if choice == "0":
            print("Exiting...")
            break

        elif choice == "1":
            filename = input("Enter TXT filename: ").strip()
            if not filename.endswith(".txt"):
                print("Must end with .txt\n")
                continue

        else:
            print("Invalid option.\n")

if __name__ == "__main__":
    main()