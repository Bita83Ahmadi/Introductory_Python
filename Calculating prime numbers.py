#------------ 1. introduction ----------------
print("calculating prime numbers...\n")
# -------------- 2. valuable ------------------
result = 0
# ---------------- 3. user --------------------
num = eval(input("Enter a number:"))
# -------------- 4. prossecing ----------------
for i in range (2, num-1):
    if num % i != 0:
        result += 0
    else:
        result += 1
# ---------------- 5. result ------------------
if result == 0:
    print("It's a prime number.")
else:
    print("It's not a prime number.")
