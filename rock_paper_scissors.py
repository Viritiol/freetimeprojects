import random
options = ["Rock", "Paper", "Scissors"]
computer_option = random.choice(options)
user_option = input("Choose: ").capitalize()

if computer_option == "Rock":
    print(computer_option)
    if user_option == "Rock":
        print("Tie.")
    elif user_option == "Paper":
        print("You win.")
    elif user_option == "Scissors":
        print("You lost.")

if computer_option == "Paper":
    print(computer_option)
    if user_option == "Rock":
        print("You lost.")
    elif user_option == "Paper":
        print("Tied.")
    elif user_option == "Scissors":
        print("You win.")


if computer_option == "Scissors":
    print(computer_option)
    if user_option == "Rock":
        print("You win.")
    elif user_option == "Paper":
        print("You lost.")
    elif user_option == "Scissors":
        print("Tied.")