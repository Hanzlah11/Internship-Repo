import random

print("=== Welcome to rolling dice simulator ===")

is_rolling = True

while is_rolling:
    print("Rolling pair of Dices: ")

    roll_1 = random.randint(1, 6)
    roll_2 = random.randint(1, 6)

    print(f"Result: ({roll_1}, {roll_2})")
    choice = input("Do you wish to roll Again Y/N: ")
    choice = choice.lower()
    if choice == 'n':
        is_rolling = False
    elif choice != 'y':
        while choice != 'y' and choice != 'n': 
            choice = input("Invalid choice, enter your choice again (Y/N): ")
        if choice == 'n':
            is_rolling = False 

print("=== Thank you for using our program ===")



