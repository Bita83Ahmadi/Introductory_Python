print("Calculate volume and surface_area of Sphere...\n")

radius = eval(input("Enter radius: "))
#----------------
volume = (4 / 3) * 3.14 * radius ** 3

surface_area = 4 * 3.14 * radius ** 2
#----------------
print('-' * 20)
print("volume:", volume)
print("surface_area:", surface_area)
