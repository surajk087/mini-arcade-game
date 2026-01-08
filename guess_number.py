import sys
import random
import argparse


def guess_number(name="player1"):
    gameCount = 0
    playerWins = 0

    def play_guessNumber():
        nonlocal gameCount
        nonlocal playerWins
        nonlocal name

        playerchoice = int(
            input(f"{name} Guess the number I am thinking of......1,2 or 3:"))

        if playerchoice not in [1, 2, 3]:
            print(f"\n{name} please enter 1,2 or 3")
            return play_guessNumber()

        pythonchoice = random.choice([1, 2, 3])              # py choice

        print(f"\nPython's Choice: {pythonchoice}")
        print(f"{name}'s choice:{playerchoice}")

        def winner():
            nonlocal playerWins
            nonlocal gameCount
            if playerchoice == pythonchoice:
                print(f"\nCongrats 🎉🎉 {name} You win !\n")
                playerWins += 1
            else:
                print(f"\nOops 😓😓 {name} You Loose !\n")
        winner()
        gameCount += 1

        print(f"Game Count:{gameCount}\n")
        print(f"{name}'s Win:{playerWins}\n")
        percentWin = ((playerWins)/(gameCount))*100
        print(f"{name}'s winning percentage:{percentWin}%\n")

        print(f"Wanna Play Again {name}?\n")
        playagain = input("Enter Y for yes and N for no :")
        while True:
            if playagain.lower()  in ["y", "n"]:
                break

        if playagain.lower() == "y":
            return play_guessNumber()
        else:
            print(f"\nBye {name} Thanks For Playing!\n")
            if __name__ == "__main__":
                sys.exit(f"Bye {name}!")
            else:
                return

    return play_guessNumber

# guess_number("sk")

if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Provides a personal game experience of guessing"
    )

    parser.add_argument(
        "-n", "--name", metavar="name",
        default="player1",
        required=False, help="The name of the person playing the game"
    )

    args = parser.parse_args()

    game = guess_number(args.name)
    game()
