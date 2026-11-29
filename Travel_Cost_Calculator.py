# Grace Borchers
# Travel Costs
# 9/11/2025
# This code calculates the costs of the inputs for travel expensies
# Developed using IDL
# I have also accepted the bonus challenge with the 2 decimal placess



total_miles_driven = int(input("Enter Miles Driven as an Integer:"))
gallons_of_gasoline = float(input("Enter Gallons of Gasoline Purchased as a Decimal:") )
cost_per_gallon = float(input("Enter Price Per Gallon in Dollars and Cents:"))
print('')
miles_per_gallon = total_miles_driven / gallons_of_gasoline 
total_cost = gallons_of_gasoline * cost_per_gallon
miles_traveled = total_miles_driven

print("Travel Cost Calculator")
print("-----------------------")
print('')
print("Number of Miles Traveled:", miles_traveled)
print("Number of Gallons Used:", gallons_of_gasoline)
print(f'Gas Mileage: {miles_per_gallon:.2f} Miles Per Gallon.')
print(f'Total Trip Cost: $ {total_cost:.2f}')
