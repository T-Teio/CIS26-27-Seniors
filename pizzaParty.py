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
totalCost_Dollar = math.ceil(totalCost_Pennies / DOLLAR)
totalCost_Quarter = math.ceil(totalCost_Pennies / QUARTER)
totalCost_Dime = math.ceil(totalCost_Pennies / DIME)
totalCost_Nickel = math.ceil(totalCost_Pennies / NICKEL)

print("Organizer Name: ", name)
print("Number of guests: ", guests)
print("Slices per guest: ", slicesPerGuest)
print("Price per pizza: %0.2f" % pizzaCost)
print("Cash paid (Whole Dollars): $", budget)
print("\n\n")
print("PIZZA PARTY PLAN FOR ", name.upper)
print(BORDER)
print("Guests: ", guests)
print("Slices needed: ", totalSlices)
print("Leftover slices: ", leftOver)
print("------------------------------------")
print("Subtotal: %0.2f"% subTotal)
print("Tax: %0.2f"% (taxAmount / DOLLAR))
print("Total: %0.2f"% totalCost_Pennies / DOLLAR)
print("Paid: %0.2f"% budget)
print("Change: %0.2f"% budget - (totalCost_Pennies / DOLLAR))








