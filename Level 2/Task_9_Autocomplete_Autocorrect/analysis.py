
import os
import csv
import difflib

# Project paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "words_alpha.txt")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

os.makedirs(OUTPUT_DIR, exist_ok=True)


# Step 1: Load English word dictionary
def load_dictionary():
    with open(DATA_PATH, "r", encoding="utf-8") as file:
        words = [line.strip().lower() for line in file if line.strip()]

    # Remove duplicate words
    words = sorted(set(words))

    print("Dictionary loaded successfully!")
    print("Total words:", len(words))

    return words


# Step 2: Autocomplete function
def autocomplete(prefix, words, limit=10):
    prefix = prefix.lower().strip()

    if not prefix:
        return []

    suggestions = [
        word for word in words
        if word.startswith(prefix)
    ]

    return suggestions[:limit]


# Step 3: Autocorrect function
def autocorrect(word, words, limit=5):
    word = word.lower().strip()

    if not word:
        return []

    if word in words:
        return [word]

    suggestions = difflib.get_close_matches(
        word,
        words,
        n=limit,
        cutoff=0.65
    )

    return suggestions


# Step 4: Save autocomplete results
def save_autocomplete_results(words):
    test_prefixes = ["app", "data", "comp", "pro", "anal"]

    output_path = os.path.join(
        OUTPUT_DIR, "autocomplete_results.csv"
    )

    with open(output_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Prefix", "Suggested Words"])

        for prefix in test_prefixes:
            suggestions = autocomplete(prefix, words)
            writer.writerow([prefix, ", ".join(suggestions)])

    print("Autocomplete results saved!")


# Step 5: Save autocorrect results
def save_autocorrect_results(words):
    test_words = [
        "pythn",
        "analytcs",
        "machne",
        "progrmming",
        "databse"
    ]

    output_path = os.path.join(
        OUTPUT_DIR, "autocorrect_results.csv"
    )

    with open(output_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Incorrect Word", "Correct Suggestions"])

        for word in test_words:
            suggestions = autocorrect(word, words)
            writer.writerow([word, ", ".join(suggestions)])

    print("Autocorrect results saved!")


# Step 6: Interactive user interface
def interactive_demo(words):
    print("\n===================================")
    print(" AUTOCOMPLETE AND AUTOCORRECT SYSTEM")
    print("===================================")

    while True:
        print("\n1. Autocomplete")
        print("2. Autocorrect")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            prefix = input("Enter a word prefix: ")
            suggestions = autocomplete(prefix, words)

            print("\nAutocomplete suggestions:")
            if suggestions:
                for suggestion in suggestions:
                    print("-", suggestion)
            else:
                print("No suggestions found.")

        elif choice == "2":
            word = input("Enter a word to correct: ")
            suggestions = autocorrect(word, words)

            print("\nAutocorrect suggestions:")
            if suggestions:
                for suggestion in suggestions:
                    print("-", suggestion)
            else:
                print("No suggestions found.")

        elif choice == "3":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice. Please try again.")


# Main program
if __name__ == "__main__":
    print("===================================")
    print("AUTOCOMPLETE AND AUTOCORRECT PROJECT")
    print("===================================")

    dictionary = load_dictionary()

    save_autocomplete_results(dictionary)
    save_autocorrect_results(dictionary)

    interactive_demo(dictionary)

    print("\nPROJECT COMPLETED!")
