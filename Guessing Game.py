#Number Guessing Game
#Import Random Function
import random

#General Print
print("Welcome to Number Guessing Game.")

#User Input 1
print("\nSelect an option from here.")
Highest_Score = []
while True:
    print("1. New Game \n2. Highest Score \n3. Exit")
    user_input1 = input("Enter choise (1/2/3): ").strip()

    #if/else Statement 1
    if user_input1 == "1":
        while True:
            print("\nSelect level. \n1. Easy \n2. Medium \n3. Hard")

            #User Input 2
            user_input2 = input("Enter choise (1/2/3): ").strip()

            #Defination Making
            #Dedination - Easy Lavel
            def Easy():
                global Highest_Score
                number = random.randint(1, 100)
                attempts = 0
                while True:
                    UNGI = int(input("Guess a number (1-100): "))
                    attempts += 1
                    if UNGI < number:
                        print("Too low!")
                    elif UNGI > number:
                        print("Too high!")
                    else:
                        print(f"Correct! It took you {attempts} atttems." )
                        Highest_Score.append(attempts)
                        print("\nDo you want to try again?")
                        while True:                
                            UYN_input = input("(Yes/No): ").strip().lower()
                            if UYN_input in ["yes", "y"]:
                                return
                            elif UYN_input in ["no", "n"]:
                                print("Thank you for playing Number Guessing Game.")
                                break
                                break
                                break
                            else:
                                print("Invalid chose! Please choise correct option.")


            #Defination - Medium Lavel
            def Medium():
                number = random.randint(1, 1000)
                attempts = 0
                while True:
                    UNGI = int(input("Guess a number (1-1000): "))
                    attempts += 1
                    if UNGI < number:
                        print("Too low!")
                    elif UNGI > number:
                        print("Too high!")
                    else:
                        print(f"Correct! It took you {attempts} atttems." )
                        print("\nDo you want to try again?")
                        while True:                
                            UYN_input = input("(Yes/No): ").strip().lower()
                            if UYN_input in ["yes", "y"]:
                                return
                            elif UYN_input in ["no", "n"]:
                                print("Thank you for playing Number Guessing Game.")
                                exit()
                            else:
                                print("Invalid chose! Please choise correct option.")

            #Defination - Hard Lavel
            def Hard():
                number = random.randint(1, 10000)
                attempts = 0
                while True:
                    UNGI = int(input("Guess a number (1-10000): "))
                    attempts += 1
                    if UNGI < number:
                        print("Too low!")
                    elif UNGI > number:
                        print("Too high!")
                    else:
                        print(f"Correct! It took you {attempts} atttems." )
                        print("\nDo you want to try again?")
                        while True:                
                            UYN_input = input("(Yes/No): ").strip().lower()
                            if UYN_input in ["yes", "y"]:
                                return
                            elif UYN_input in ["no", "n"]:
                                print("Thank you for playing Number Guessing Game.")
                                exit()
                            else:
                                print("Invalid chose! Please choise correct option.")  

            #if/else Statement 2
            if user_input2 == "1":
                Easy()
            elif user_input2 == "2":
                Medium()
            elif user_input2 == "3":
                Hard()
            else:
                print("Invalid choise!")
    elif user_input1 == "2":
        if not Highest_Score:
            print("No games played yet. No highest score available.\nFirst play a game.\n")
        else:
            print(min(Highest_Score))
    elif user_input1 == "3":
        print("Thank you for playing Number Guessing Game.")
        exit()
    else:
        print("Ivalid option! Please try again.")               