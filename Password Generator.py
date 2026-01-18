#Random Password Generator
#Random Function Import
import random
import string

#Welcome Print
print("Welcome to Password Generator!\n")

#User Input
print("Do you want to generate password?")
user_yn_input = input("(Yes/No): ").strip().lower()

if user_yn_input in ["yes", "y"]:
    while True:
        try:
            user_len_input = int(input("Enter password length: "))
        except:
            print("Password lenght is selected as 8 by default.")
            user_len_input = 8    
        print("Do you want to add any carecter or word of your choise?")
        user_yn_input2 = input("(Yes/No): ")
        if user_yn_input2 in ["yes", "y"]:
            while True:
                user_yn_input3 = input("Write your carecter/word here: ").strip()
                if len(user_yn_input3) <= user_len_input - 3:
                    break
                else:
                    print("Please make sure that the lenght of your provided charecter/word is at least 3 carecters shorter than the password length.\n")
                    continue
        elif user_yn_input2 in ["no", "n"]:
            break     
        else:
            print("Invalid choise! Please chose correct option.\n")
            continue
            
        #if/else Statement
        
        password = string.ascii_letters + string.digits + string.ascii_uppercase + string.digits + string.ascii_lowercase + string.punctuation
        pass_len = user_len_input - len(user_yn_input3)
        pass_choise = user_yn_input3 + "".join(random.choice(password) for i in range(pass_len))
        print("Password:", pass_choise)
        print("\nDo you want to generate a new password?")
        user_yn_input4 = input("(Yes/No): ")
        if user_yn_input4 in ["yes", "y"]:
            continue
        else:
            print("Thank you for using Password Generator!")
            break

else:
    print("Thank you for using Password Generator!")
    exit()