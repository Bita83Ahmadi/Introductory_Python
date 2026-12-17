from random import randint
#------------ 1. introduction ----------------
print("*Welcome to the Number Guessing Game*\n")
#-------------- 2. computer ------------------
com = randint(1, 100)
print(com) #Test
#---------------- 3. user --------------------
user = eval(input("Enter your guess(1-100):"))
while user < 1 or user > 100:
    user = eval(input("Try again! Enter your guess(1-100):"))
#------------ 4. prossecing ------------------
print('=' * 20)
if com < user:
    print("Your guess is larger than the number, you lost.")
elif com > user:
    print("Your guess is smaller than the number, you lost.")
else:
    print("Congratulations! You guessed the number correctly!")

