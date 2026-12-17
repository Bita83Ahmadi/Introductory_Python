from math import pi
# -------------------- Function --------------------
def circle(r):
    area = pi * pow(r, 2)
    perimeter = 2 * pi * r
    return area, perimeter
#----------------- introduction --------------------
print("Calculate Area and perimeter of Circle...\n")
# --------------------- User -----------------------
radius = eval(input("Enter radius:"))
# ------------------- Variable ---------------------
_, p = circle(radius)
a, _ = circle(radius)
# -------------------- Result ----------------------
print('-' * 20)
print("area:", round(a,2))
print("perimeter:", round(p,2))
