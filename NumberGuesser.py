import random as rn

computer_choice = rn.randint(1, 100)

Is_Guessed = False

while not Is_Guessed:
    try:
        choice = int(input("Guess the Number: "))
    except ValueError:
        print("Kindly enter an integer")
        continue
    if choice == computer_choice:
        print(f"You won!, Congratulations on guessing: {choice}")
        Is_Guessed = True

    elif choice > computer_choice:
        print(f"Kindly guess again, the number is lower than {choice}")
    else:
        print(f"Kindly guess again, the number is higher than {choice}")