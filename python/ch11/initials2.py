##
# Section 11.12 - Input and Output, part1: User Input
##

# --- Example 1: reading text -----------
print("\n\n")
first = input("Enter your first name: ")
second = input("Enter your best friend's first name: ")

initials = first[0] + "&" + second[0]
print("initials: ", initials)

# --- Example 2: reading an Integer (two step version) -----------
userInput = input("How many bottles are you buying? ")
bottles = int(userInput)

# --- Example 3: reading an Integer (one step version) -----------
price = float(input("Price per bottle: "))
total = bottles * price
print("Total price: $", total)

# --- Example 4: why conversion matters -----------
a = input("type a number: ")
b = input("type another number: ")
print("withought converting:", a + b)
print("after converting:", int(a) + int(b))