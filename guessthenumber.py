import random

number = random.randint(1, 100)
while True:
    guess = int(input("Guess: "))

    if guess > number:
        print("Too high")

    elif guess < number:
        print("Too low")

    elif guess == number:
        print("Right on the mark")
        break


