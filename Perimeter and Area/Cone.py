print("Calculate volume and surface_area of Cone...\n")

height = eval(input("Enter height: "))
radius = eval(input("Enter radius: "))
#----------------
volume = (1 / 3) * 3.14 * (radius ** 2) * height

temp_1 = 3.14 * radius
temp_2 = (radius ** 2) + (height ** 2)
surface_area = temp_1 * (temp_2 ** (1 / 2))
#----------------
print('-' * 20)
print("volume:", volume)
print("surface_area:", surface_area)
