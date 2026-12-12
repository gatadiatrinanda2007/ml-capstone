"""Hangman: a word-guessing game for the terminal.

Basic-level project (Fun Projects list, problem 7).

How it works
------------
1. The computer picks a random word from WORDS.
2. The word is shown masked with underscores, e.g. "_ _ _ _ _ _".
3. The player guesses one letter at a time.
   - Correct guess: the letter is revealed everywhere it appears.
   - Wrong guess: the player loses one of MAX_WRONG lives.
4. The player wins by revealing every letter, and loses when lives run out.

Run it with:  python hangman.py
"""

import random

# Words the game can choose from. Add more to make the game harder to memorise.
WORDS = [
    "python", "algorithm", "variable", "function", "database",
    "network", "machine", "learning", "dataset", "feature",
    "neuron", "cluster", "regression", "gradient", "kernel",
]

MAX_WRONG = 6  # number of wrong guesses allowed (head, body, 2 arms, 2 legs)

# ASCII drawings of the gallows, indexed by number of wrong guesses (0..6).
STAGES = [
    "\n  +---+\n  |   |\n      |\n      |\n      |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n      |\n      |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n  |   |\n      |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n /|   |\n      |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n /|\\  |\n      |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n /|\\  |\n /    |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n /|\\  |\n / \\  |\n      |\n=========",
]


def choose_word(words=WORDS):
    """Return a random word from the list."""
    return random.choice(words)


def mask_word(word, guessed):
    """Return the word with unguessed letters replaced by underscores.

    Example: mask_word("python", {"p", "o"}) -> "p _ _ _ o _"
    """
    return " ".join(letter if letter in guessed else "_" for letter in word)


def is_won(word, guessed):
    """The player wins when every letter of the word has been guessed."""
    return all(letter in guessed for letter in word)


def read_guess(already_guessed):
    """Ask for a single new letter, repeating until the input is valid."""
    while True:
        guess = input("Guess a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one letter (a-z).")
        elif guess in already_guessed:
            print(f"You already guessed '{guess}'. Try another letter.")
        else:
            return guess


def play():
    """Run one full game of Hangman."""
    word = choose_word()
    guessed = set()   # all letters tried so far (right and wrong)
    wrong = 0         # number of wrong guesses so far

    print("=== HANGMAN ===")
    while wrong < MAX_WRONG and not is_won(word, guessed):
        print(STAGES[wrong])
        print("\nWord:", mask_word(word, guessed))
        print("Guessed:", " ".join(sorted(guessed)) or "-")
        print(f"Lives left: {MAX_WRONG - wrong}")

        guess = read_guess(guessed)
        guessed.add(guess)

        if guess in word:
            print(f"Good guess! '{guess}' is in the word.")
        else:
            wrong += 1
            print(f"Sorry, '{guess}' is not in the word.")

    print(STAGES[wrong])
    if is_won(word, guessed):
        print(f"\nYou win! The word was '{word}'.")
    else:
        print(f"\nGame over. The word was '{word}'.")


if __name__ == "__main__":
    # Keep playing until the player says no.
    while True:
        play()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break
