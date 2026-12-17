print("Calculate Volume and SurfaceArea of Rectangular prism...\n")

height = eval(input("Enter height: "))
width = eval(input("Enter width: "))
lenght = eval(input("Enter lenght: "))
#--------------------
Volume = height * width * lenght

SA_1 = 2 * lenght * height 
SA_2 = 2 * width * height
SA_3 = 2 * width * lenght
SurfaceArea = SA_1 + SA_2 + SA_3
#--------------------
print("-" * 20)
print("Volume: ", Volume)
print("SurfaceArea: ", SurfaceArea)
