# ==========================================
# Task 4: Rock-Paper-Scissors Game
#
# Objective:
# Create an interactive Rock-Paper-Scissors
# game where a user plays against the computer.
#
# Features:
# - User Choice Input
# - Random Computer Choice
# - Winner Detection
# - Score Tracking
# - Multiple Rounds
# - Play Again Option
# - Input Validation
#
# ==========================================

import random


def get_computer_choice():
    """Generate a random choice for the computer."""
    return random.choice(["rock", "paper", "scissors"])


def determine_winner(user_choice, computer_choice):
    """Determine the winner of the round."""

    if user_choice == computer_choice:
        return "tie"

    winning_rules = {
        "rock": "scissors",
        "paper": "rock",
        "scissors": "paper"
    }

    if winning_rules[user_choice] == computer_choice:
        return "user"
    else:
        return "computer"


def get_user_choice():
    """Get and validate user input."""

    while True:
        choice = input(
            "\nEnter your choice (Rock/Paper/Scissors): "
        ).strip().lower()

        if choice in ["rock", "paper", "scissors"]:
            return choice

        print("❌ Invalid choice. Please enter Rock, Paper, or Scissors.")


def play_game():
    """Main game function."""

    user_score = 0
    computer_score = 0

    print("=" * 50)
    print("🎮 WELCOME TO ROCK-PAPER-SCISSORS")
    print("=" * 50)
    print("\nRules:")
    print("• Rock beats Scissors")
    print("• Scissors beats Paper")
    print("• Paper beats Rock")

    while True:

        # Get choices
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()

        print("\n----- Round Result -----")
        print(f"Your Choice     : {user_choice.title()}")
        print(f"Computer Choice : {computer_choice.title()}")

        # Determine winner
        result = determine_winner(user_choice, computer_choice)

        if result == "tie":
            print("🤝 It's a Tie!")
        elif result == "user":
            print("🎉 You Win This Round!")
            user_score += 1
        else:
            print("💻 Computer Wins This Round!")
            computer_score += 1

        # Display scores
        print("\n📊 Current Score")
        print(f"User     : {user_score}")
        print(f"Computer : {computer_score}")

        # Play again option
        while True:
            play_again = input(
                "\nDo you want to play another round? (Y/N): "
            ).strip().lower()

            if play_again in ["y", "yes"]:
                break
            elif play_again in ["n", "no"]:
                print("\n========== FINAL SCORE ==========")
                print(f"User Score     : {user_score}")
                print(f"Computer Score : {computer_score}")

                if user_score > computer_score:
                    print("🏆 Congratulations! You Won the Game!")
                elif computer_score > user_score:
                    print("💻 Computer Won the Game!")
                else:
                    print("🤝 The Game Ended in a Tie!")

                print("\nThank you for playing!")
                return
            else:
                print("❌ Please enter Y or N.")


# Start the game
play_game()
