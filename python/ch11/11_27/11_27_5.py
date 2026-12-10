# Variables
num1 = int(input("Give a number: "))
num2 = int(input("Give a different number: "))

# Printing and math stuffs
print("Sum: %10d" % (num1 + num2))
print("Difference: %3d" % (num1 - num2))
print("Product: %6d" % (num1 * num2))
print("Average:      %.2f" % ((num1 * num2) / 2))
print("The Distance: %1d" % (abs(num1 - num2)))
print("The max: %6d" % (max(num1, num2)))
print("The min: %6d" % (min(num1, num2)))
# Formatting is fun