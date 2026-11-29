# Grace Borchers
# Chapter 5 Homework
# 9/28/2025
# This program tells if the inputs that are entered are valid integers and characters
# Developed using IDLE

#Title Statement
print("Data validation routines for integer and character")
print("--------------------------------------------------")
# Statement for Integers

while True:
    entered_integer = input("Enter an integer >= 0:")

    if entered_integer.isdigit():
        entered_integer = int(entered_integer)
        print("You ented;",(entered_integer))
        break
    else:
        print("Invalid Entry. Try again.")

print("")
# Statement for Characters


    
letters = ['a','A','b','B','c','C','d','D','f','F']
while True:
    entered_letter = input("Enter a Character a-f (excluding 'e'), upper or lower case:")

    if entered_letter in letters:
        print("You entered",(entered_letter))
        break
    else:
        print("invalid Entry. Try again.")
