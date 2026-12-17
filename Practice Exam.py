from random import choice, randint
# ----------------- 1. Functions -------------------
def lower_chr():
    x = ord('a') # 97
    y = ord('z') # 122
    temp = randint(x, y)
    return chr(temp)

def upper_chr():
    x = ord('A') 
    y = ord('Z') 
    temp = randint(x, y)
    return chr(temp)

def digit():
    x = ord('0') 
    y = ord('9') 
    temp = randint(x, y)
    return chr(temp)

def sign():
    s = "@#$%^&*()"
    return choice(s)
# ----------------- 2. Processing -------------------
n = randint(8, 18)

password = ""

for i in range(n):
    tas = randint(0, 3)

    if tas == 0:
        password += lower_chr()
    elif tas == 1:
        password += upper_chr()
    elif tas == 2:
        password += digit()
    else: #elif tas == 3:
        password += sign()   
# ------------------- 3. Result ---------------------
print("Password:", password)
