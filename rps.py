# rps=rock,paper,scissor

import sys
import random
from enum import Enum


def rps(name="playerone"):
    game_count = 0
    player_wins = 0
    python_wins = 0

    def play_rps():
        nonlocal name
        nonlocal player_wins
        nonlocal python_wins
        nonlocal game_count

        class RPS(Enum):
            ROCK = 1
            PAPER = 2
            SCISSOR = 3

        playerchoice = input(
            f"\n{name},Please enter....\n1 for rock,\n2 for paper or\n3 for scissors:\n\n")
        


        player = int(playerchoice)
        if playerchoice not in ["1", "2", "3"]:
            print(f"{name} please enter 1,2 or 3")
            return play_rps()
        


        computerchoice = random.choice("123")

        computer = int(computerchoice)

        print(f"\n{name} You choose {str(RPS(player)).replace("RPS.", "").title()}.")
        print(f"Python choose {str(RPS(computer)).replace("RPS.", "").title()}.\n")

        
        def decide_winner(player, computer):
            nonlocal player_wins
            nonlocal python_wins
            nonlocal name
            if player == 1 and computer == 3:
                player_wins += 1
                return f"🎉 {name} win!"
            elif player == 2 and computer == 1:
                player_wins += 1
                return f"🎉 {name} win!"
            elif player == 3 and computer == 2:
                player_wins += 1
                return f"🎉 {name} win!"
            elif player == computer:
                return "😮 Tie game!"
            else:
                python_wins += 1
                return f"🐍 Pyhton wins!\nSoryy,{name}...😥"

        game_result = decide_winner(player, computer)
        print(game_result)

        nonlocal game_count
        game_count += 1

        print(f"\nGame Count: {(game_count)}")
        print(f"\nPython wins:{(python_wins)}")
        print(f"\n{name}'s wins:{(player_wins)}")

        print(f"\nPlay again,{name}?")
        while True:
            playagain = input("\nY for yes \nQ to quit\n\n")
            if playagain.lower() not in ["y", "q"]:
                continue
            else:
                break

        if playagain.lower() == "y":
            return play_rps()
        else:
            print("\n🥳🙌🥳")
            print("Thank You For Playing!\n")
            if __name__ == "__main__":
                sys.exit(f"Bye {name}!")
            else:
                return

    return play_rps


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Provides a personal game experience."
    )

    # parser.add_argument(
    #     "-n","--name",metavar="name",
    #     required=True,help="The name of the person playng the game."
    # )
    parser.add_argument(
        "-n", "--name", metavar="name",
        default="PlayerOne",
        required=False, help="The name of the person playng the game."
    )   # this will made to run directly without command line argument i.e argument is not compulsory

    args = parser.parse_args()

    rock_paper_scissors = rps(args.name)
    rock_paper_scissors()
