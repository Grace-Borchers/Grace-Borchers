# Grace Borchers
# Chapter 4 Homework
# 9//19/25
# This program calculates the total bill after a discounted mouse price based off of the number of mice purchased
# Developed using IDLE

# Inputs / Vriables
number_of_mice = int(input("How many 2.4GHz Wireless Optical Mice would you like to Purchase?"))

                     
# Discounts Statemenet
if number_of_mice == 1:
    price = 6.63

elif number_of_mice == 2:
    price = 6.30

elif number_of_mice == 3:
    price = 6.23
     
elif number_of_mice >= 4:
    price = 6.17


print("You've Purchased", (number_of_mice), "2.4GHz Wireless Optical Mice")
print("At a unit price of $",(price), "each")
print("Your subtotal for this order is: $", (price * number_of_mice))
if number_of_mice < 3:
    shipping_costs = 2.99
    print("Calculated shipping costs are: $",(shipping_costs))
else:
    shipping_costs = 0.00
    print("Calculated shipping costs are: $",(shipping_costs)) 
subtotal = price * number_of_mice
total_bill = subtotal + shipping_costs
print("Your total bill comes to:$",(total_bill))
print("Thank you for your oder!!!")
