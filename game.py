import random 

while True:
    print("\n1. Play Game")
    print("2. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nChoose:")
        print("1. Stone")
        print("2. Paper")
        print("3. Scissor")

        user_choice = input("Enter (1/2/3): ")

        option = ("stone", "paper", "scissor")

        if user_choice not in ("1", "2", "3"):
            print("Invalid input!")
            continue

        user = option[int(user_choice) - 1]   # convert number → word
        computer = random.choice(option)

        print("You chose:", user)
        print("Computer choice:", computer)

        if user == computer:
            print("Draw!")
        elif (user == "stone" and computer == "scissor") or \
             (user == "paper" and computer == "stone") or \
             (user == "scissor" and computer == "paper"):
            print("User won the game!")
        else:
            print("Computer won the game!")

    elif choice == "2":
        print("Now exit the game")
        break

    else:
        print("Invalid choice, try again!")
        