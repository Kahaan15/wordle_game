import random
import sys

Green = "\033[42m\033[30m"
Yellow = "\033[43m\033[30m"
Grey = "\033[100m\033[30m"
Reset = "\033[0m"

def load_words(five_letter_word_file):
    with open(five_letter_word_file, 'r') as f:
        words = [line.strip().lower() for line in f if line.strip()]
    return words, set(words)

def choose_word(words):
    return random.choice(words)

def checker(wordle_wordle: str, guess_word: str):
    assert len(wordle_wordle) == len(guess_word) == 5
    status = ['grey'] * 5
    wordle_chars = list(wordle_wordle)

    # First pass: greens
    for i in range(5):
        if guess_word[i] == wordle_chars[i]:
            status[i] = 'green'
            wordle_chars[i] = None

    # Second pass: yellows
    for j in range(5):
        if status[j] == 'grey' and guess_word[j] in wordle_chars:
            status[j] = 'yellow'
            index = wordle_chars.index(guess_word[j])
            wordle_chars[index] = None
    
    return status

def colour_output(guess: str, status_list):
    output = []
    for ch, st in zip(guess, status_list):
        if st == 'green':
            output.append(f"{Green}{ch.upper()}{Reset}")
        elif st == 'yellow':
            output.append(f"{Yellow}{ch.upper()}{Reset}")
        else:
            output.append(f"{Grey}{ch.upper()}{Reset}")    
    return " ".join(output)

def get_guess(valid_guess, attempt_num, attempt_total):
    while True:
        guess = input(f"Attempt {attempt_num}/{attempt_total} - Enter your 5-letter guess: ").strip().lower()
        
        if len(guess) != 5 or not guess.isalpha():
            print("Please enter a 5-letter word.")
            continue

        if guess not in valid_guess:
            print("Word not in valid word list. Try again.")
            continue

        return guess

def play_wordle(words, valid_guesses, max_attempts=6):
    wordle_word = choose_word(words)

    for attempt in range(1, max_attempts + 1):
        guess = get_guess(valid_guesses, attempt, max_attempts)
        status_list = checker(wordle_word, guess)
        print(colour_output(guess, status_list))

        if guess == wordle_word:
            print(f"Congratulations! You've guessed the word '{wordle_word}' correctly!")
            return

    print(f"Sorry, you've reached the maximum number of attempts. The word was '{wordle_word}'.")

if __name__ == "__main__":
    try:
        WORDS, VALID_GUESSES = load_words("five_letter_words.txt")
    except FileNotFoundError:
        print("Couldn't find 'five_letter_words.txt'. Make sure it's in the same folder.")
        sys.exit(1)

    play_wordle(WORDS, VALID_GUESSES)
