print("Calculate Perimeter and Area of Trapezoid...\n")

height = eval(input("Enter height: "))
side_1 = eval(input("Enter side_1: "))
side_2 = eval(input("Enter side_2: "))
base_1 = eval(input("Enter base_1: "))
base_2 = eval(input("Enter base_2: "))
#--------------------
Perimeter = side_1 + side_2 + base_1 + base_2

Area = (1 / 2) * (base_1 + base_2) * height
#--------------------
print("-" * 20)
print("Perimeter: ", Perimeter)
print("Area: ", Area)
