#------------ 1. introduction ----------------
print("calculating min and max...\n")
#-------------- 2. valuable ------------------
ls = []
max_ = 0
min_ = 0
n = 5
#---------------- 3. user --------------------
for i in range(n):
    print("Enter the number", i + 1 ,':')
    num = eval(input())
    ls.append(num)
#------------ 4. prossecing ------------------
for i in ls:
    if i > max_:
        max_ = i
    elif i < min_:
        min_ = i
#--------------- 5. result -------------------
print('=' * 20)
print("max:", max_)
print("min:", min_)
