"""Simple tests for the pure functions in hangman.py.

Run with:  python test_hangman.py
(No extra libraries needed.)
"""

import hangman


def test_mask_word_hides_unguessed_letters():
    assert hangman.mask_word("python", set()) == "_ _ _ _ _ _"
    assert hangman.mask_word("python", {"p", "o"}) == "p _ _ _ o _"


def test_mask_word_reveals_repeated_letters():
    assert hangman.mask_word("neuron", {"n"}) == "n _ _ _ _ n"


def test_is_won():
    assert not hangman.is_won("kernel", {"k", "e"})
    assert hangman.is_won("kernel", set("kernel"))


def test_choose_word_comes_from_list():
    for _ in range(50):
        assert hangman.choose_word(["a", "b", "c"]) in {"a", "b", "c"}


def test_every_stage_exists():
    # One drawing for each possible number of wrong guesses (0..MAX_WRONG).
    assert len(hangman.STAGES) == hangman.MAX_WRONG + 1


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("PASS", name)
