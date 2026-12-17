#------------ 1. introduction ----------------
print("Calculate the multiplication table...\n")
#---------------- 2. user --------------------
num = eval(input("Enter a number(10-99):"))
while num < 10 or num > 99:
    num = eval(input("Try again! Enter a number(10-99):"))
#------------ 3. prossecing ------------------
for i in range(1,11):
    result = num * i
    print(num, '*', i, '=', result)