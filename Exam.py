from random import randint, choice, shuffle
# ----------- 1. Introduction ---------------
print("Calculating UserNames...")
# ------------ 3. Valuabe ----------------
n = 10
usernames = []
# ------------- 2. Function -----------------
def lower_char():
    x = ord('a')
    y = ord('z')
    temp = randint(x, y)
    return chr(temp)

def upper_char():
    x = ord('A')
    y = ord('Z')
    temp = randint(x, y)
    return chr(temp)

def numbers():
    x = ord('0')
    y = ord('9')
    temp = randint(x, y)
    return chr(temp)

def alamat():
    x = "_!&*+$#^"
    return choice(x)

def us():
    username = '@'
    ls_2 = []
    tass = randint(1 ,2)
    if tass == 1:
         username += (lower_char())
    else:
          username += (upper_char())
    for _ in range(2):
        ls_2.append(lower_char())
        ls_2.append(str(numbers()))
    for _ in range(3):
        ls_2.append(upper_char())
    ls_2.append(alamat())
    shuffle(ls_2)
    for i in ls_2:
        username += i
    return username
#print(us()) #test
# ------------ 4. Processing ----------------
for i in range(n):
    usernames.append(us())
# -------------- 5. Result ------------------
print('-' * 20)
print("usernames:", usernames)
