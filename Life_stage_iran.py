print("calculate age gruop: \n")
#--------------------
Age = eval(input("Enter your age(0-130): "))
while Age < 0 or Age > 130:
    Age = eval(input("Try again Enter your age(0-130): "))
#--------------------
if 19 < Age <= 40:
    result = "Early Adulthood"
elif 2 < Age <= 12:
    result = "Childhood"
elif Age <= 2:
    result = "Infancy"
elif 40 < Age <= 65:
    result = "Middle Adulthood"
else :
    result = "Late Adulthood/Seniority"
#--------------------
print('-' * 20)    
print("you are in", result, "age stage", sep="\t")
    
