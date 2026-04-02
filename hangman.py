import random

hangman = [
    """
     -----
     |   |
         |
         |
         |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
         |
         |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
     |   |
         |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
    /|   |
         |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
    /|\\ |
         |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
    /|\\ |
    /    |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
    /|\\ |
    / \\ |
         |
    --------
    """
]

print("Welcome To Word Guessing Game")
words = ["python", "apple", "table", "chair"]
word = random.choice(words)
guessed_word = ["_"] * len(word)
chances = 6
guessed_letters = []

while chances > 0 and "_" in guessed_word:
    print("\n" + " ".join(guessed_word))
    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter a single valid letter")
        continue

    if guess in guessed_letters:
        print("Already guessed")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct!")
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
    else:                                   # FIX 1: wrong guess only on incorrect letter
        chances -= 1
        print("Wrong guess!")
        print(hangman[6 - chances])
        print("Chances left:", chances)

    if chances == 3:                        # FIX 2: removed duplicate hint
        print("Hint: First letter is", word[0])

# Final Result
if "_" not in guessed_word:
    print("\nYou Win! Word is:", word)
else:
    print("\nGame Over! Word was:", word)
