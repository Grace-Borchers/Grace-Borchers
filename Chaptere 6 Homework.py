# Grace Borchers
# Chapter 6 Homework
# 10/10/2025
# This program will evaulate particular inputs based off of the menu of selections in the beginning
#Developed using IDLE
#Print Menu Function Here
def get_menu_choice():
    menu = (
        "*******************************************\n"
        "*         DATA VALIDATION MENU            *\n"
        "*                                         *\n"
        "*   1 - Validate Integer                  *\n"
        "*   2 - Validate Character (bonus)        *\n"
        "*   3 - Exit Program                      *\n"
        "*                                         *\n"
        "*******************************************\n"
        "Enter your choice (1-3): "
    )
    return input(menu)

#Validate Integer Function Here
def validateInteger(prompt):
   while True:
    entered_integer = input(prompt)
    if entered_integer.isdigit():
        entered_integer = int(entered_integer)
        return entered_integer
        break
    else:
        print("Invalid Entry. Try again.")
    

    # Statement for Integers

print("")

#Validate Character Function Here
def validateCharacter(prompt):
    letters = ['a','A','b','B','c','C','d','D','f','F']
    while True:
        entered_letter = input(prompt)
        if entered_letter in letters:
            return entered_letter
        else:
            print("Invalid Entry. Try again.")
   

# Main Function goes here
def main():
    while True:
        choice =get_menu_choice()
        
        if choice == '1':
            integer = validateInteger("Enter a positive integer >= 0: ")
            print("You entered:", integer)
        elif choice == '2':
            character = validateCharacter("Enter a Character a-f (excluding 'e'), upper or lower case:")
            print("You entered character:", character)
        elif choice == '3':
            print("Note: this exits the program")
            break
        else:
            print("Invalid choice. Please enter 1,2, or 3.")

# Invoke the main function here. In this way, when the program runs,
# it recognizes all the functions, but must have a starting point.
# This is that starting point (by invoking the main function)
main()
