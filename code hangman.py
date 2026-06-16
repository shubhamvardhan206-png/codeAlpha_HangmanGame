# ============================================================
#  CodeAlpha Internship — TASK 1: Hangman Game
#  Author  : Shubham Vardhan
#  GitHub  : CodeAlpha_HangmanGame
# ============================================================

import random

# ── Hangman ASCII art stages (6 wrong guesses allowed) ──────
HANGMAN_STAGES = [
    """
       -----
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """,
]

# ── Word list (5 predefined words as per task scope) ─────────
WORD_LIST = ["python", "django", "github", "hangman", "database"]

MAX_WRONG = 6


def get_display_word(word: str, guessed: set) -> str:
    """Return word with unguessed letters as underscores."""
    return " ".join(letter if letter in guessed else "_" for letter in word)


def play_hangman():
    word = random.choice(WORD_LIST)
    guessed_letters: set = set()
    wrong_guesses: int = 0
    correct_letters: set = set(word)

    print("\n" + "=" * 40)
    print("   Welcome to HANGMAN! 🎮")
    print("=" * 40)
    print(f"   The word has {len(word)} letters. Good luck!\n")

    while wrong_guesses < MAX_WRONG:
        print(HANGMAN_STAGES[wrong_guesses])
        print(f"   Word  : {get_display_word(word, guessed_letters)}")
        print(f"   Wrong guesses left : {MAX_WRONG - wrong_guesses}")
        if guessed_letters:
            print(f"   Letters tried : {', '.join(sorted(guessed_letters))}")

        # ── Check win ─────────────────────────────────────────
        if correct_letters.issubset(guessed_letters):
            print(f"\n🎉 You WON! The word was: '{word.upper()}'")
            break

        # ── Get input ─────────────────────────────────────────
        guess = input("\n   Enter a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("   ⚠  Please enter a single alphabet letter.")
            continue

        if guess in guessed_letters:
            print(f"   ℹ  You already tried '{guess}'. Try another.")
            continue

        guessed_letters.add(guess)

        if guess in word:
            print(f"   ✅ Good guess! '{guess}' is in the word.")
        else:
            wrong_guesses += 1
            print(f"   ❌ '{guess}' is NOT in the word.")

    else:
        # Ran out of guesses
        print(HANGMAN_STAGES[MAX_WRONG])
        print(f"\n💀 Game Over! The word was: '{word.upper()}'")

    print("\n" + "=" * 40)


def main():
    while True:
        play_hangman()
        again = input("\n   Play again? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            print("\n   Thanks for playing Hangman! Goodbye! 👋\n")
            break


if __name__ == "__main__":
    main()