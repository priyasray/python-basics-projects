import json, time, sys

contacts = {}    #Dictionary For Saving Contact Input

def save_contact():     #Saving ContactInfo From Contact Dictionary To JSON File
    with open("contacts.json", "w") as f:
        json.dump(contacts, f)

def load_contact():     #For Showing Contacts
    global contacts
    with open("contacts.json", "r") as f:
        contacts = json.load(f)

load_contact()     #For Always Load Previous Contacts

while True:
    print("\n📒 Contact Book\n1.Add Contact\n2.View Contacts\n3.Search Contact\n4.Remove Contact\n5.Exit")  #User Choise Option
    user_input = input("Choise an option: ").strip()    #User Choise Input

    #if/else Statement
    if user_input == "1":
        while True:
            name = input("Enter name: ").strip()
            if name in contacts:
                print(f"{name} is already availavle! Please enter another name.\n")
            else:
                phone = input("Enter number: ").strip()
                contacts[name] = phone
                save_contact()
                print("✅ Contact saved!")
                print("Loading", end="")
                for i in range(5):
                    print(".", end="", flush=True)
                    time.sleep(1)
                break

    elif user_input == "2":
        for name, phone in contacts.items():
            print(f"{name}: {phone}")

    elif user_input == "3":
        name = input("Enter name to search: ").strip()
        if name in contacts:
            print(f"{name}: {contacts[name]}")
        else:
            print("❌ Contact not found.")

    elif user_input == "4":
        name = input("Enter name to remove: ").strip()
        if name in contacts:
            del contacts[name]
            save_contact()
            print(f"{name} removed successfully!")
        else:
            print("❌ Contact not found.")

    elif user_input == "5":
        print("Goodbye 👋")
        exit()
    else:
        print("Please choose a valid option!")
