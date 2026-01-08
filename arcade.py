import sys
from guess_number import guess_number
from rps import rps


def play_game(name="PlayerOne"):
    welcome_back = False
    while True:
        if welcome_back == True:
            print(f"\n{name} welcome back to the Arcade menu.")

        playerChoice = input(
            f"{name} Please choose a game:\n1 = Rock Paper Scissors\n2 = Guess My Number\n\nOr press \"x\"to exit the Arcade\n\n")

        if playerChoice not in ["1", "2", "x"]:
            print(f"Invalid entry!\n Please enter 1,2 or x")
            return play_game(name)

        welcome_back = True

        if playerChoice == "1":
            rps_game = rps(name)
            rps_game()
        elif playerChoice == "2":
            guessnno = guess_number(name)
            guessnno()
        else:
            print("\nSee you next time!")
            sys.exit(f"Bye {name}!")


# play_game()
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Provides a personal gaming experience"
    )

    parser.add_argument(
        "-n", "--name", metavar="name",
        default="Player1", required=False, help="The name of the player playing the game"
    )

    args = parser.parse_args()
    print(f"\n{args.name},welcome to the Arcade!")
    play_game(args.name)
