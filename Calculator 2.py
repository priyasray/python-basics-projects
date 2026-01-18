#Calculator Building
#Defination Making
def Plus(x, y):
    return x + y
def Minus(x, y):
    return x - y
def Multiply(x, y):
    return x * y
def Devide(x, y):
    if y == 0:
        return "Cannot devide by 0"
    return x / y
def Power(x, y):
    return x ** y
    
#Main Loop
while True:   
    #General Prints
    print("Select Operator")
    print("1. Plus(+)")
    print("2. Minus(-)")
    print("3. Multiply(×)")
    print("4. Devide(÷)")
    print("5. Power(^)")

    #User Input
    User_choise = input("Enter Choise (1/2/3/4/5): ").strip()
    Num1 = float(input("Enter 1st number: "))
    if User_choise in ["1", "2", "3", "4"]:
        Num2 = float(input("Enter 2nd number: "))
    else:
        Num3 = int(input("Enter power number: "))   

    #if\else Statement
    if User_choise == "1":
        print("Result:", Plus(Num1, Num2))
    elif User_choise == "2":
        print("Result:", Minus(Num1, Num2))
    elif User_choise == "3":
        print("Result:", Multiply(Num1, Num2))
    elif User_choise == "4":
        print("Result:", Devide(Num1, Num2))
    elif User_choise == "5":
        print("Result:", Power(Num1, Num3))   
    else:
        print("Invalid input!\nPlease Chose a valid option.")

    print("\nDo you want to try again?")
    user_yn_chose = input("(Yes/No): ").strip().lower()
    if user_yn_chose == "no":
        print("Thank you for using My Calculator!")
        break
    else:
        print("Invalid option selected!\n")
        
    