# Grace Borchers
# Midterm Assigment
# 10/18/2025
# This program plays Rock, Paper, Scissors against the computer
# Developed Using Idle

import random
#Computer Random Variable Function
def computer_choice():
    return random.randint(1, 3)

# Determing Winner Function
def winner(user, computer):
    if user == computer:
        return "It's a draw!"
    elif (user == 1 and computer == 3) or \
         (user == 2 and computer == 1) or \
         (user == 3 and computer == 2):
        return "You win!"
    else:
        return "Computer wins!"
# Transfering from number to word position Function
def input_transfering(user_input):
    if user_input == 1:
        return "Rock"
    elif user_input == 2:
        return "Paper"
    elif user_input == 3:
        return "scissors"
    else:
        return "Invalid Input"

repeat_game = "y"
while repeat_game.lower() == "y":
    user_input = int(input("Enter Rock(1), Paper(2) or Scissors (3):"))
    

    computer_input = computer_choice()
    user_sign = input_transfering(user_input)
    computer_sign = input_transfering(computer_input)
    champion = winner(user_input, computer_input)
    print(f"Computer is {computer_sign}. You are {user_sign}. {champion}")
    repeat_game = input("Would you like to play again? Enter <Y> or <y> to continue:")
