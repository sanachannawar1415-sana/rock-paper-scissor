
import random

print("================================")
print("     ROCK PAPER SCISSORS GAME")
print("================================")

choices = ["rock", "paper", "scissors"]

user_score = 0
computer_score = 0
ties = 0

while True:
    print("\nChoose your option:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")
    print("4. Quit")

    user_choice = input("\nEnter your choice (1-4): ")

    if user_choice == "4":
        break

    if user_choice not in ["1", "2", "3"]:
        print("Invalid choice! Please try again.")
        continue

    user = choices[int(user_choice) - 1]
    computer = random.choice(choices)

    print("\nYou chose:", user)
    print("Computer chose:", computer)

    if user == computer:
        print("Result: It's a tie!")
        ties += 1

    elif (
        (user == "rock" and computer == "scissors") or
        (user == "paper" and computer == "rock") or
        (user == "scissors" and computer == "paper")
    ):
        print("Result: You win!")
        user_score += 1

    else:
        print("Result: Computer wins!")
        computer_score += 1

    print("\n---------- SCORE ----------")
    print("Your Score:", user_score)
    print("Computer Score:", computer_score)
    print("Ties:", ties)
    print("---------------------------")

print("\n================================")
print("           FINAL SCORE")
print("================================")
print("Your Score:", user_score)
print("Computer Score:", computer_score)
print("Ties:", ties)
print("\nThank you for playing!")