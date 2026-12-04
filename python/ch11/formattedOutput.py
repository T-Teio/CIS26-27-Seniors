##
# Sectio n 11.12 - Input and Output, part2: Formatted Output
##

price = 1.215962441314554
quantity = 24
item = "Soda"

# --- unformatted vs formatted  -----------
print("Unformatted:", price)
print("Formatted:  %.2f" % price)

# --- field width: right-justified in 10 characters -----------
print("[%10.2f]" % price)

# --- the three basic specifiers ----------
print("%d" % quantity)
print("%f" % price)
print("%s" % item)

# -- Specifier cheat sheet (brackets show the field) -----------
print("[%5d]" % 24)
print("[%05d]" % 24)
print("[%+5d]" % 24)
print("[%9s]" % "Price:")
print("[%-9s]" % "Price:")
print("%d%%" % 50)

# --- Several values at once: use parentheses, and matched left to right -----------
total = quantity * 1.25
print("quantity: %d, total: %10.2f" % (quantity, total))

# --- A neat table: left-justify labels, right-justify numbers ----------
print("\n\n")
print("%-10s %10d" % ("Quantity:", 24))
print("%-10s %10.2f" % ("Price:", 17.29))

# --- Formatting also fixes roundoff display (Common Error 11.2.1) ----------
print("%2f" % (4.25 * 100))
print("%.2f" % (4.25))