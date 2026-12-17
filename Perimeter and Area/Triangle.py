print("Calculate Perimeter and Area of Triangle...\n")

height = eval(input("Enter height: "))
side_1 = eval(input("Enter side_1: "))
side_2 = eval(input("Enter side_2: "))
base = eval(input("Enter base: "))
#--------------------
Perimeter = side_1 + side_2 + base

Area = base * height / 2
#--------------------
print("-" * 20)
print("Perimeter: ", Perimeter)
print("Area: ", Area)
