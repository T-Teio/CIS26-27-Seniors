##
# Section 11.14 - Worked example: computing cost of stamps
# a stamp machine takes dollar bills and gives first class stamps
#and returns the change as penny stamps
#
# The 7-step process: 
#   1. Understand the problem
#   2. Work an example by hand
#       1-- // 49 = 2 first-class stamps
#       100 - 2 * 49 = 2 penny stamps
#   3. Pseudocode:
#       Read the number of dollars from the user
#       convert dollars to pennies (dollars * 100)
#       First class stamps = pennies // stamp price
#       Change = pennies - first class stamps * stamp price
#       Print the number of first-class stamps
#       Print the number of penny stamps (the change)
#
#   4. Variables and constants: all integers (we will use // and %)
#   5. Turn pseudocode into Python
#   6. Add input and output
#   7. Put it together and test with the hand example
#
#   First test case: 1
#   Second test case: 5
#   Third test case: 10
##

# The book uses 40 cent stamps. Create constants for the things we do know
FIRST_CLASS_STAMP_PRICE = 49    #CENTS
PENNIES_PER_DOLLAR = 100

dollars = int(input("Enter number of dollars: "))

firstClassStamps = PENNIES_PER_DOLLAR * dollars // FIRST_CLASS_STAMP_PRICE
change = PENNIES_PER_DOLLAR * dollars - firstClassStamps * FIRST_CLASS_STAMP_PRICE

print("First class stamps: %6d" % firstClassStamps)
print("Penny stamps: %12d"% change)