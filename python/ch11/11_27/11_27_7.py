# math stuffs
from math import pi
# variables and stuff
radius = int(input("Give me radius: "))
# circles
area = pi * radius ** 2
circumference = radius * (2 * pi)
#spheres
volume = 1.3 * pi * radius ** 3
surfaceArea = 4 * pi * radius

#printed stuffs
print("If you are working with circles:")
print("The area is: ", area)
print("the circumference is: ", circumference)
print("\n")
print("If you are working with spheres:")
print("The volume is: ", volume)
print("The surface area is: ", surfaceArea)
