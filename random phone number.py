from random import randint, choice
from time import time
# ---------------- 1. Introduction ------------------
print("* Generate non-duplicate Mobile Number *\n")
# ------------------ 2. Variable --------------------
irancell = ["0939","0935"]
hamrahaval = ["0911","0916"]
rightel = ["0922","0921"]
# ----------------- 3. Start time -------------------
time_1 = time()
# -------------------- 4. User ----------------------
operator = input("Enter your Operator(Irancell,Hamrahaval,Rightel):").lower().strip()
while operator != "irancell" and operator != "hamrahaval" and operator != "rightel":
      operator = input("Try again! Enter your Operator(Irancell,HamrahAval,Rightel):")\
       .lower().strip()
      
n = eval(input("How many do you want? (8000-100000):"))
while n < 8000 or n > 100000:
    n = eval(input("Try again! How many do you want? (8000-100000):"))
# ----------------- 5. Processing -------------------
numbers = []
tekrari = 0
while n != len(numbers):
      phone = choice(operator)
      for j in range(7):
            phone += str(randint(0, 9))
      if phone not in numbers:
            numbers.append(phone)
      else:
            tekrari += 1
# ------------------- 6. Result ---------------------
print('-' * 20)
print("Number of Phone Numbers:", len(numbers))
print("Number of duplicate numbers that were not added:", tekrari)
# ------------------ 7. End time --------------------
time_2 = time()
time_ = time_2 - time_1
print("Time:", round(time_ , 2))
