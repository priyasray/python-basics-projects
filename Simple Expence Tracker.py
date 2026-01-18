#Simple Expence Tracker
User_Expence  = []
#Defination Making
def add_expence():
    expence_name = input("Enter expence name: ")
    expence_ammount= float(input("Enter expence ammount: "))
    User_Expence.append((expence_name, expence_ammount))
    print("Expence added.")

def show_expence():
    for exname, examm in User_Expence:
        print(f"{exname}: ${examm}")
        total = sum(examm for _, examm in User_Expence)
        print(f"Total: ${total}")

while True:
    print("\n1. Add Expence \n2. Show Expence \n3. Exit")
    user_input = input("Choose an option: ")

    if user_input == "1":
        add_expence()
    elif user_input == "2":
        show_expence()
    elif user_input == "3":
        print("Thank you for using Expence Tracker.")    
        exit()
    else:
        print("Invalid choise!")    

