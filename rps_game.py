import random

choices = ["rock", "paper", "scissors"]

user_score = 0
computer_score = 0

while True:
    user_choice = input("Enter rock, paper, or scissors: ").lower()

    if user_choice not in choices:
        print("Invalid input! Please choose rock, paper, or scissors.")
        continue

    computer_choice = random.choice(choices)
    print("Computer chose:", computer_choice)

    if user_choice == computer_choice:
        print("It's a tie!")
    elif user_choice == "rock":
        if computer_choice == "scissors":
            print("You win!")
            user_score += 1
        else:
            print("Computer wins!")
            computer_score += 1
    elif user_choice == "paper":
        if computer_choice == "rock":
            print("You win!")
            user_score += 1
        else:
            print("Computer wins!")
            computer_score += 1
    elif user_choice == "scissors":
        if computer_choice == "paper":
            print("You win!")
            user_score += 1
        else:
            print("Computer wins!")
            computer_score += 1

    print("Score -> You:", user_score, "Computer:", computer_score)
    play_again = input("Play again? (yes/no): ").lower()
    if play_again != "yes":
        break