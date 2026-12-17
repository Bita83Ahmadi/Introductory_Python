print("Calculate Perimeter and Area of Parallelogram...\n")

height = eval(input("Enter height: "))
side = eval(input("Enter side: "))
base = eval(input("Enter base: "))
#--------------------
Perimeter = 2 * side + 2 * base

Area = base * height
#--------------------
print("-" * 20)
print("Perimeter: ", Perimeter)
print("Area: ", Area)
