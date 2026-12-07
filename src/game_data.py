# Code for the rock paper scissors game
import random

valid_choices = ["rock", "paper", "scissors"]
player_stats = {"wins": 0, "losses": 0, "ties": 0}


def player_choice():
    player_choice = (
        input("\nChoose Rock | Paper | Scissors: ").strip().lower()
    )  # these methods are for data validation
    computer_choice = random.choice(valid_choices)
    while player_choice not in valid_choices:
        print("Invalid Option: Try again")
        player_choice = input("Choose Rock | Paper | Scissors: ").strip().lower()

    if player_choice == computer_choice:
        player_stats["ties"] += 1
        print("It's a tie")
    elif player_choice == "rock" and computer_choice == "scissors":
        player_stats["wins"] += 1
        print(" Player won!!!")
    elif player_choice == "paper" and computer_choice == "rock":
        player_stats["wins"] += 1
        print(" Player won!!!")
    elif player_choice == "scissors" and computer_choice == "paper":
        player_stats["wins"] += 1
        print(" Player won!!!")
    else:
        player_stats["losses"] += 1
        print("You Lose!!")


# code for the stats choice


def calculate_stats(player_stats):
    total_games = player_stats["wins"] + player_stats["losses"] + player_stats["ties"]

    if total_games < 5:
        print("\nYou must play five games to view stats")
        return True
    else:
        win_percentage = round((player_stats["wins"] / total_games) * 100)
        result = win_percentage, total_games
        return result


def view_stats(player_stats):
    result = calculate_stats(player_stats)

    if result == True:
        return True
    else:
        win_percentage = result[0]
        total_games = result[1]
        print(f"\nWins: {player_stats['wins']}")
        print(f"Ties: {player_stats['ties']}")
        print(f"Losses: {player_stats['losses']}")
        print(f"You have played {total_games} games")
        print(f"Your win rate is {win_percentage}%")
