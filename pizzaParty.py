###
# Pizza party project - How to: format and do calculations to make a nice looking reciept
# Brief Description
#
#   Understand the problem: inputs =name, guests, slicesPerGuest, pizzaCost, budget , outputs =tax, totals, and change 
#   Variables and constants: SLICESPERPIZZA, SALESTAX, DOLLAR, QUARTER, DIME, NICKEL

import math
SLICESPERPIZZA = 8
SALESTAX = 0.08
DOLLAR = 100
QUARTER = 25
DIME = 10
NICKEL = 5
BORDER = "======================================"
name = input("Organizer name: ")
guests = int(input("Number of guests: "))
slicesPerGuest = int(input("Slices per guest: "))
totalSlices = guests * slicesPerGuest
pizzaToOrder = math.ceil(totalSlices / SLICESPERPIZZA)
leftOver = pizzaToOrder * SLICESPERPIZZA - totalSlices
pizzaCost = float(input("Cost per pizza: $"))
budget = float(input("Cash payed in whole dollars: $"))
subTotal = math.ceil(pizzaToOrder * pizzaCost)
subTotal_Cents =  math.ceil(subTotal * 100)
taxAmount = (subTotal_Cents * SALESTAX)
totalCost_Pennies = subTotal_Cents + taxAmount
budget_Pennies = round(budget * 100)
remaining_Pennies = budget_Pennies - totalCost_Pennies
change_Dollar = int(remaining_Pennies // DOLLAR)
remaining_Pennies = remaining_Pennies % DOLLAR
change_Quarter = int(remaining_Pennies // QUARTER)
remaining_Pennies = remaining_Pennies % QUARTER
change_Dime = int(remaining_Pennies // DIME)
remaining_Pennies = remaining_Pennies % DIME
change_Nickel = int(remaining_Pennies // NICKEL)
remaining_Pennies = int(remaining_Pennies % NICKEL)

print("\n\n")
print("PIZZA PARTY PLAN FOR", name.upper())
print(BORDER)
print(f"{'Guests:':<20}{guests:>16}")
print(f"{'Slices needed:':<20}{totalSlices:>16}")
print(f"{'Leftover slices:':<20}{leftOver:>16}")
print("--------------------------------------")
print(f"{'Subtotal:':<20}{subTotal:>16.2f}")
print(f"{'Tax (8%):':<20}{taxAmount / DOLLAR:>16.2f}")
print(f"{'Total:':<20}{totalCost_Pennies / DOLLAR:>16.2f}")
print(f"{'Paid:':<20}{budget:>16.2f}")
print("Give back: ", change_Dollar, "dollars ", change_Quarter, "quarters ", change_Dime, "dimes ", change_Nickel, "nickels ", remaining_Pennies, "pennies.")

#CONCEPT QUESTIONS:
#1. Total   | 126.26|
#2. it is safer than working in dollars because the calculations are more exact and it is much harder to convert dollars into change than it is to convert pennies.
#3. It always rounds up because +7 forces the number to be divisible by 8 and increases the number by 1 causing it to round up
#   3.1: 9
#   3.2: 9
#   3.3: 10
#5. (can't do number 4) Because one is an issue with binary/digital computers being incapable of percieving some specific numbers while the other is a bug and was an issue created by falty programming.
