print("Calculate volume and surface_area of Cylinder...\n")

height = eval(input("Enter height: " ))
radius = eval(input("Enter radius: "))
#----------------
volume = 3.14 * (radius ** 2) * height

temp_1 = (2 * 3.14) * radius * height
temp_2 = (2 * 3.14) * (radius ** 2)
surface_area = temp_1 + temp_2
#----------------
print('-' * 20)
print("volume:", volume)
print("surface_area:", surface_area)
