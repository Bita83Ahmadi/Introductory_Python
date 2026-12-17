from random import randint
# ---------------- 1. Introduction ------------------
print("* Generate Random National Bank Card Number *\n")
# ---------------- 2. Variable ----------------------
prefix = ['6','0','3','7','9','9']
# ---------------- 3. Processing --------------------
for i in range(10):
    prefix += str(randint(0,9))
#print(prefix)#Testing

ls = []
for i in range(16):
    ls += str(prefix[i])
    if i == 4 or i == 9 or i == 14:
        ls.insert(i,'-')
#print(ls)#Testing

cartnum = ""
for i in range(19):
    cartnum += str(ls[i])
# ---------------- 4. Result ------------------------
print("Your Cart Number:", cartnum)

