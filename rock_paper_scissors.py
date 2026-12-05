import random

rock = "👊"
paper = "🖐"
scissors = "✌"

print("Welcome to the rock paper scissors game")
enter = input("Press Enter to continue or type (Help) for the rules: ").capitalize()
if enter == "Help":
    print("""
           *********************RULES******************
           1).you choose and the computer chooses
           2).rock smashes scissors -> rock wins
           3).scissors cuts paper -> scissors wins
           4).paper covers rock -> paper wins
    """)

choice = input("Enter your choice (rock, paper, scissors): ").lower()

if choice not in ["rock", "paper", "scissors"]:
    print("Invalid choice")
    print("Please enter rock, paper or scissors")
else:
    if choice == "rock":
        print("You chose rock\n", rock)
    elif choice == "paper":
        print("You chose paper\n", paper)
    else:
        print("You chose scissors\n", scissors)

    computer = random.choice(["rock", "paper", "scissors"])
    if computer == "rock":
        print("Computer chose rock\n", rock)
    elif computer == "paper":
        print("Computer chose paper\n", paper)
    else:
        print("Computer chose scissors\n", scissors)

    if choice == computer:
        print("It's a tie")
    elif (
        (choice == "rock" and computer == "scissors")
        or (choice == "scissors" and computer == "paper")
        or (choice == "paper" and computer == "rock")
    ):
        print("You win")
    else:
        print("You lose")
