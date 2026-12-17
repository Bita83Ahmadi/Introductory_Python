from random import randint
# ------------ 1. introduction ----------------
print("Calculating the second largest number...\n")
# -------------- 2. valuable ------------------
ls = []
# ------------ 3. prossecing ------------------
while len(ls) != 30:
    ls.append(randint(20,100))
print(ls) #Test

#in teknik baraye baze manfi dar khobe:
if ls[0] > ls[1]:
    max_ = ls[0]
    max_2 = ls[1]
else:
    max_ = ls[1]
    max_2 = ls[0]
    
for i in ls:
    if i > max_:
        max_ = i
    elif max_ > i and i > max_2:
        max_2 = i
# --------------- 4. result -------------------
print('=' * 20)
print("max:", max_)
print("second max:", max_2)
