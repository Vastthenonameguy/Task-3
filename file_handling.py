def process_file(filename, old_word, new_word):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

        if old_word in content:
            updated_content = content.replace(old_word, new_word)

            with open(filename, "w", encoding="utf-8") as file:
                file.write(updated_content)

            print(f"\nSuccessfully replaced '{old_word}' with '{new_word}' in {filename}.")
        else:
            print(f"\nThe word '{old_word}' was not found in the file.")

    except FileNotFoundError:
        print("\nError: The file does not exist.")
    except PermissionError:
        print("\nError: Permission denied while accessing the file.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")


if __name__ == "__main__":
    filename = "data.txt"

    print("📂 Basic File Handling Program")
    print("This program reads a file, replaces a word, and saves the changes.\n")

    print("Enter the word you want to replace:")
    old_word = input("> ").strip()

    print("Enter the new word:")
    new_word = input("> ").strip()

    process_file(filename, old_word, new_word)

    input("\nPress Enter to exit...")