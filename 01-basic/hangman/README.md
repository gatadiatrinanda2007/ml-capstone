# Hangman (Basic level)

**Problem (Fun Projects list, #7):** create a word-guessing game where the user guesses letters to reveal a hidden word.

## How to run
```bash
python hangman.py          # play
python test_hangman.py     # run the tests
```
Only the Python standard library is used (`random`).

## How the game works
1. A random word is chosen from a list.
2. The word is shown as underscores. The player guesses one letter at a time.
3. A correct letter is revealed in every position where it occurs. A wrong letter costs one of 6 lives and draws more of the gallows.
4. The player wins by revealing the whole word and loses when the lives run out.

## Design
| Function | Job |
|---|---|
| `choose_word` | pick a random word |
| `mask_word` | build the display string (`p _ _ _ o _`) |
| `is_won` | check whether every letter has been guessed |
| `read_guess` | ask for input until it is a single new letter (handles invalid and repeated input) |
| `play` | the main game loop |

The pure functions (`mask_word`, `is_won`, `choose_word`) are separated from the input/output code so that they can be tested without typing, which is what `test_hangman.py` does.

## Possible extensions
Difficulty levels by word length, a word list loaded from a file, a score across rounds.
