#Dice Rolling Game
import random

try:
    while True:
        user_input = input("Press ENTER to roll the dice...")
        print("You rolled:",random.randint(1,6))
        print("Do you want to roll again?")
        while True:
            yn_input = input("(Yes/No): ").strip().lower()
            if yn_input in ["yes", "y"]:
                break
            elif yn_input in ["no", "n"]:
                print("Game over!")
                exit()
            else:
                print("Please chose a valid option.")
except KeyboardInterrupt:
    print("Please chose a valid option.")