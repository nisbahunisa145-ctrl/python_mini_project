import random
import re
from collections import Counter

# Common words to exclude from the "most common words" ranking.
# All words are still included in the total word count.
STOP_WORDS = {
    "the", "is", "a", "an", "and", "or", "of", "to",
    "in", "on", "for", "it", "this", "that", "was",
    "are", "with", "as", "by", "be", "will", "i"
}


def number_guessing_game():
    print("\n===== NUMBER GUESSING GAME =====")
    print("I have selected a number between 1 and 100.")

    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        user_input = input("Enter your guess (1-100): ").strip()

        # Check whether the input is a valid integer.
        try:
            guess = int(user_input)
        except ValueError:
            print("Please enter a valid whole number.")
            continue

        # Check the allowed range.
        if guess < 1 or guess > 100:
            print("Your guess must be between 1 and 100.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print("\nCorrect! You guessed the number.")
            break

    # Scoring rule: 100 points initially, minus 10
    # points for each additional valid attempt.
    score = max(10, 100 - (attempts - 1) * 10)

    print(f"The secret number was: {secret_number}")
    print(f"Attempts: {attempts}")
    print(f"Your score: {score}/100")


def word_counter():
    print("\n===== WORD COUNTER =====")
    file_path = input("Enter the text file path: ").strip()

    try:
        # The with block automatically closes the file.
        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()

    except FileNotFoundError:
        print("Error: File not found. Please check the file path.")
        return
    except UnicodeDecodeError:
        print("Error: The file could not be read as UTF-8 text.")
        return
    except OSError as error:
        print(f"Error reading file: {error}")
        return

    # Convert text to lowercase and extract words.
    # This removes punctuation from the word boundaries.
    words = re.findall(r"\b[a-zA-Z0-9']+\b", text.lower())

    if not words:
        print("The file is empty or contains no recognizable words.")
        print("Total words: 0")
        print("Unique words: 0")
        return

    # Count all words, including repeated words.
    word_counts = Counter(words)

    print("\n========== WORD COUNTER ==========")
    print(f"Total words: {len(words)}")
    print(f"Unique words: {len(word_counts)}")

    # Exclude common words from the ranking so that
    # words such as 'the' and 'is' do not dominate it.
    filtered_counts = {
        word: count
        for word, count in word_counts.items()
        if word not in STOP_WORDS
    }

    # Sort by frequency from highest to lowest.
    sorted_words = sorted(
        filtered_counts.items(),
        key=lambda item: (-item[1], item[0])
    )

    print("\nMost common words (excluding common words):")

    if not sorted_words:
        print("No words remain after filtering common words.")
    else:
        for word, count in sorted_words[:10]:
            print(f"{word}: {count}")


def main():
    while True:
        print("\n====================================")
        print("       PYTHON MINI PROJECT")
        print("====================================")
        print("1. Number Guessing Game")
        print("2. Word Counter")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            number_guessing_game()
        elif choice == "2":
            word_counter()
        elif choice == "3":
            print("Thank you for using the program!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()