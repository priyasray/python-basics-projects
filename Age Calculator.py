# Age Calculator 
#Import Module
import datetime

#User Input
user_input = int(input("Enter your birth year: "))

#Function Call
current_year = datetime.datetime.now().year

#Calculate Age
user_age = current_year - user_input

#Final Output
print(f"You are {user_age} years old.")