##
# Chapter 11.8 - 11.11
# Strings, Character Values, Escape Sequences, and Unicode
##

# ===============================
# PART 1 - String literals and length (11.8)
# ===============================

print("------ part 1 - String literals and length ------")

greeting = "Hello"    #Double quotes
reply = 'Hi there'    #Single quotes
message = 'he said "hello"'    #single quotes let us use double quotes inside
contraction = "It's Friday"    #double quotes let us use single quotes inside

print(greeting)
print(reply)
print(message)
print(contraction)

print(len("World!"))      #6
print(len("Harry"))       #5
empty = ""
print(len(empty))         #0
print(len(" "))           #1


# ===============================
# PART 2 - Concatenation (+) and repetition (*) (11.8)
# ===============================

print("\n------ part 2 - Concatenation (+) and repetition (*) ------")

firstName = "Paul"
lastName = "Vile"
print(firstName + lastName)
print(firstName + " " + lastName)

equals = "=" * 30
print(equals)

print("Echo...") * 5
print("ab" + "cd")
print("cat" + " " + "dog")