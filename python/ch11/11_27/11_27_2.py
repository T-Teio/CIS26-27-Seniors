#Thing 2
LETTERWIDTH = 8.5 #inches
LETTERHEIGHT = 11 #inches
from math import sqrt

perimeter = 2 * (LETTERHEIGHT * LETTERWIDTH)
diagonal = sqrt(LETTERHEIGHT**2 + LETTERWIDTH**2)

print("Perimeter is: ", perimeter, "inches", "Diagonal is: ", diagonal, "inches")