from random import randint
#------------ 1. introduction ----------------
print("calculating numbers...\n")
#-------------- 2. valuable ------------------
even, odd, positive, negative = 0, 0, 0, 0
#---------------- 3. list --------------------
ls = []
for i in range(50):
    num = randint(-100,100)
    ls.append(num)
print(ls) #Testing
#------------ 4. prossecing ------------------
for i in ls:
    if i % 2 == 0:
        even += 1
    else:
        odd += 1
    if i > 0:
        positive += 1
    else:
        negative += 1
#--------------- 5. result -------------------
print('=' * 20)
print("even:", even)
print("odd:", odd)
print("Positive:", positive)
print("Negative:", negative)
