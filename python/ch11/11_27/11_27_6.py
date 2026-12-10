# variables + math yippee
meters = int(input("Give distance in meters: "))
miles = meters / 1609.34
feet = meters / 0.3048
inches = meters / 0.0254

#printing the stuff and limiting decimal points so the number isn't too big
print(meters, "meters in miles: %.2f" % miles)
print(meters, "meters in feet: %.2f" % feet)
print(meters, "meters in inches: %.2f" % inches)

