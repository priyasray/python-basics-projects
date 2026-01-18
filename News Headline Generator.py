#1- import the random module
import random

#2- create subjects
Subjects = [  "Elon Musk",
    "Taylor Swift",
    "Cristiano Ronaldo",
    "Narendra Modi",
    "Barack Obama",
    "Lionel Messi",
    "Mark Zuckerberg",
    "Emma Watson",
    "Dwayne Johnson",
    "Bill Gates"]

Actions = [
    "Twerkstruggling",
    "Nosefluting",
    "Catwalking",
    "Snaccing",
    "TikToking",
    "Sleepdancing",
    "Chairspinning",
    "Laughsnorting",
    "Selfieing",
    "Socksliding"
]

Places_or_things = [
    "on top of BurjKhalifa.",
    "at TimesSquare.",
    "inside SiliconValley office.",
    "in front of RedSquare.",
    "under ShibpurBridge.",
    "near GulshanCircle1.",
    "at the KolkataBookFair.",
    "on MarineDrive.",
    "inside a HollywoodBoulevard cafe.",
    "beside TrafalgarSquare statue."
]

# 3 Start the headline generation loop
while True:
    subject = random.choice(Subjects)
    action = random.choice(Actions)
    things = random.choice(Places_or_things)
    headline = f"BREAKING NEWS: {subject} {action} {things}"
    print("\n" + headline)

    user_input = input("\nDo you want another headlin?\nYes/No: ").strip().lower()
    if user_input == "no":
        break

#print gooodbye messege
print("\nThanks for using the Fake News Headline Generator. Have a good day!")
