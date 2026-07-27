pin = 1989
i = 0

while i < 3:
    guessed_pin = int(input("Enter PIN: "))
    if guessed_pin == pin:
        print("Acces Granted!")
        break
    else:
        print("Wrong PIN.")
    i += 1
if i == 3:
    print("Access Denied.")