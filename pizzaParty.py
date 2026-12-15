import math
SLICESPERPIZZA = 8
SALESTAX = 0.08
DOLLAR = 100
QUARTER = 25
DIME = 10
NICKEL = 5
BORDER = "==============================================="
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
print("PIZZA PARTY PLAN FOR",name.upper())
print(BORDER)
print("Guests: ", guests)
print("Slices needed: ", totalSlices)
print("Leftover slices: ", leftOver)
print("------------------------------------")
print("Subtotal: %0.2f"% subTotal)
print("Tax (8%): %0.2f"% (taxAmount / DOLLAR))
print("Total: %0.2f"% (totalCost_Pennies / DOLLAR))
print("Paid: %0.2f"% budget)
print("Change: %0.2f"% (budget - (totalCost_Pennies / DOLLAR)))
print("Give back: ", change_Dollar, "dollars ", change_Quarter, "quarters ", change_Dime, "dimes ", change_Nickel, "nickels ", remaining_Pennies, "pennies.")








