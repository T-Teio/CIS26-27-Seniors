#Senior Badge Builder
#This program builds a printable class badge from a few pieces of data.
#not dealing with input() function yet, all data hard coded

# --------------------------------------
# STEP 1 - Store the data (string literals and numbers)
# --------------------------------------
firstName = "Lucas"
lastName = "Cantwell"
gradyear = 2027
program = "Computer & Information Science"
motto = "yuh"
idText = "7865"

# --------------------------------------
# STEP 2 - Build names with indexing, methods, and concatenation
# --------------------------------------
fullName = firstName + " " + lastName
initials = firstName[0] + lastName[0]
lastLetter = lastName[-1]

# Username: first initial + last name all lowercase + last 2 digits of grad year
# grad year - cuurently an int, so it needs to be converted
yearText = str(gradyear)
username = firstName[0] + lastName.lower() + yearText[-2] + yearText[-1]

# --------------------------------------
# STEP 3 - convert between numbers and strings
# --------------------------------------
studentId = int(idText)
badgeNumber = studentId * 10 * 7
badgeLabel = "Badge #" + str(badgeNumber)

# --------------------------------------
# STEP 4 - character codes with ord() and chr()
# --------------------------------------

firstCode = ord(initials[0])
nextLetter = chr(firstCode + 1)
secretCode = chr(ord(initials[0]) + 3) + chr(ord(initials[1]) + 3)

# --------------------------------------
# STEP 5 - print the badge (repitition, escape sequences, and unicode)
# --------------------------------------
title = "★Class of " + str(gradyear) + "★"
border = "=" * (len(program) + 15)

print("\n\n")
print(border)
print(title.upper())
print(border + "\n")
print("name: " + fullName.upper())
print("initials: " + initials + "   (last letter of last name: " + lastLetter + ")")
print("Username: " + username)
print("Program: " + program)
print(badgeLabel)
print("motto:    \"" + motto + "\"")
print(border)
print("secret code: " + secretCode + "\nCode for " + initials[0] + " is " + str(firstCode) + ", next letter is " + nextLetter)
print("saved to C:\\Badges\\" + username + ".txt")
print("the star symbol has unicode " + str(ord("★")))
print("Name length: " + str(len(fullName)) + " characters (the space counts)")


print("\n\n")

