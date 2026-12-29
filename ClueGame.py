"""
Alexis Carvajal Lorenzo
Cornerstone Of Engineering
Angelina Jay
10/24/2026


"""
import random

play_again = "yes"

while play_again == "yes":

    # Possible answers
    levels = ["1", "5", "10"]
    modes = ["fatigue", "overload", "embrittlement"]

    # Computer chooses the answers
    correct_level = random.choice(levels)
    correct_mode = random.choice(modes)

    # Create clues
    clues = []

    for level in levels:
        if level != correct_level:
            clues.append("The level is not " + level)

    for mode in modes:
        if mode != correct_mode:
            clues.append("The mode is not " + mode)

    turns = 0
    won = False

    print("Welcome to the Failure Game!")
    print("You have 4 turns!")

    # Game loop
    while turns < 4 and won == False:

        print()
        print("Turn", turns + 1)
        choice = input("Investigate (i) or guess (g)? ").lower()

        if choice == "i":

            # Give a random clue
            clue = random.choice(clues)
            print(clue)
            clues.remove(clue)

            turns = turns + 1

        elif choice == "g":

            # Player enters answers
            guess_level = input("Level (1, 5, 10): ")
            guess_mode = input("Mode (fatigue, overload, embrittlement): ").lower()

            # Check for invalid answers
            if guess_level not in levels or guess_mode not in modes:
                print("Invalid answer. Try again.")

            else:
                turns = turns + 1

                # Check if both answers are correct
                if guess_level == correct_level and guess_mode == correct_mode:
                    print("You win!")
                    won = True

                else:
                    print("Wrong guess!")

        else:
            print("Invalid choice. Enter i or g.")

    # Game ends after 4 turns
    if won == False:
        print("Game over!")
        print("Correct level:", correct_level)
        print("Correct mode:", correct_mode)

    # Ask player to play again
    play_again = input("Play again? (yes/no): ").lower()

    while play_again != "yes" and play_again != "no":
        print("Invalid answer.")
        play_again = input("Play again? (yes/no): ").lower()

print("Thanks for playing!")