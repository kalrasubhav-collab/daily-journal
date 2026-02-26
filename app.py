import os
from datetime import datetime


# Directory where all journal files are stored
JOURNAL_DIR = "journals"


def ensure_journal_dir():
    """Create the journals/ folder if it doesn't exist yet."""
    if not os.path.exists(JOURNAL_DIR):
        os.makedirs(JOURNAL_DIR)


def write_entry():
    """Prompt the user for a journal entry and save it with a timestamp."""
    print("\n--- New Journal Entry ---")
    entry = input("Write your entry:\n> ")

    if not entry.strip():
        print("Empty entry — nothing saved.")
        return

    # Use the current date as the filename so each day gets one file
    today = datetime.now().strftime("%Y-%m-%d")
    filename = os.path.join(JOURNAL_DIR, f"{today}.txt")

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Append to today's file (supports multiple entries per day)
    with open(filename, "a") as f:
        f.write(f"[{timestamp}]\n{entry}\n\n")

    print(f"Entry saved to {filename}")


def read_entries():
    """Read and display all journal entries, oldest first."""
    print("\n--- All Journal Entries ---")

    files = sorted(get_journal_files())

    if not files:
        print("No journal entries found.")
        return

    for filepath in files:
        # Print the date from the filename as a header
        basename = os.path.basename(filepath)
        date_label = basename.replace(".txt", "")
        print(f"\n=== {date_label} ===")

        with open(filepath, "r") as f:
            print(f.read())


def search_entries():
    """Search all journal entries for a keyword (case-insensitive)."""
    print("\n--- Search Entries ---")
    keyword = input("Enter search keyword: ").strip()

    if not keyword:
        print("No keyword entered.")
        return

    files = sorted(get_journal_files())
    found = False

    for filepath in files:
        with open(filepath, "r") as f:
            lines = f.readlines()

        # Check each line for the keyword
        matching_lines = [
            line for line in lines if keyword.lower() in line.lower()
        ]

        if matching_lines:
            found = True
            basename = os.path.basename(filepath)
            date_label = basename.replace(".txt", "")
            print(f"\n=== {date_label} ===")
            for line in matching_lines:
                print(line, end="")
            print()

    if not found:
        print(f'No entries found matching "{keyword}".')


def get_journal_files():
    """Return a list of all .txt files in the journals/ directory."""
    if not os.path.exists(JOURNAL_DIR):
        return []
    return [
        os.path.join(JOURNAL_DIR, f)
        for f in os.listdir(JOURNAL_DIR)
        if f.endswith(".txt")
    ]


def main():
    """Main menu loop — lets the user pick an action until they quit."""
    ensure_journal_dir()

    while True:
        print("\n===== Daily Journal =====")
        print("1. Write a new entry")
        print("2. Read all entries")
        print("3. Search entries")
        print("4. Quit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            write_entry()
        elif choice == "2":
            read_entries()
        elif choice == "3":
            search_entries()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
