print("Reverse the string...\n")
#---------------- 1. user --------------------
string = input("Enter a String: ").strip()
#-------------- 2. valuable ------------------
n = len(string)
#print(n) #Testing
n = (n + 1)
result = ""
#------------ 3. prossecing ------------------
for i in range(-1, -n, -1):
    result += string[i]
#--------------- 4. result -------------------
print('=' * 20)
print(result)


