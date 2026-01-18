#Simle To-Do List
#Create List
tasks = []

#Defination Making
def show_tasks():
    print("\nYour To-Do List:")
    for i, task in enumerate(tasks):
        print(f"{i + 1}, {task}")

def add_tasks():
    task = input("\nEnter a new task: ").strip()
    tasks.append(task)
    print("Task added.")

def remove_tasks():
    show_tasks()
    task_no = int(input("Enter task number to remove: "))
    if 0 < task_no <= len(tasks):
        print(tasks.pop(task_no - 1))
        print("Task removed.")
    else:
        print("Invalid task number! Please chose again.")
        remove_tasks()

#Main Loop
while True:
    print("\nWhat do you want?")
    print("1. Show Task")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")

    user_choise = input("Choise a option(1/2/3/4/): ").strip()

#User Choise Input Statement
    if user_choise == "1":
        if  len(tasks) == 0:
            print("Empty task!") 
            print("\nDo you want to add task?")
            user_yn_input = input("(Yes/No): ").strip().lower()
            if user_yn_input == "yes":
                add_tasks()
            elif user_yn_input == "no":
                print("\nThen select what you want.")
            else:
                print("Invalid input! Please chose a valid option.")
        else:  
          show_tasks() 
    elif user_choise == "2":
        add_tasks()
    elif user_choise == "3":
        remove_tasks()    
    elif user_choise == "4":
        print("Thank you for using My To-Do List.")
        break
    else:
        print("\nInvalid choise!\nPlease Chose again.")      