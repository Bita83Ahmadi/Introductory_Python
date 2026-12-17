#------------ 1. introduction ----------------
print("Counting the number of characters in a text...\n")
#---------------- 2. user --------------------
text = input("Enter the text: ").lower().strip()
char = input("Which character do you want to be counted? ").lower().strip()
while char not in text:
    char = input("Does not exist! Try again, witch Character do you want? ").lower().strip()
#-------------- 3. valuable ------------------
n = len(text)
result = 0
#------------ 4. prossecing ------------------
for i in range(n):
    if char == text[i]:
        result += 1
#--------------- 5. result -------------------
print('=' * 20)
print("Result:", result)
