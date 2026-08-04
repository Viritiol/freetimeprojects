words = [
    "python",
    "computer",
    "banana",
    "rocket",
    "guitar",
    "programming",
    "keyboard",
    "monitor",
    "elephant",
    "football"
]

import random
guesses = []
correct = []
lives = 6
won = True
secret_word = random.choice(words)
length = len(secret_word)
print("_ " * length)
while True:

    print()
    if lives == 0:
        print("You lost!")
        break

    guess = input("")

    if guess in guesses:
        print("Already guessed that one.")
    else:
        guesses.append(guess)

    if guess in secret_word:
        correct.append(guess)
    else:
        lives -= 1


    for letter in secret_word:
        if letter in correct:
            print(letter, end=" ")
        else:
            print("_", end=" ")
    won = True
    for letter in secret_word:
        if letter not in correct:
            won = False
    if won:
        print()
        print("You won!")
        break
    print()