print("Selling Cinema Ticket...\n")

total_tickets = 35
print('(', total_tickets,"tickets available )" )

tickets = eval(input("Enter the number of tickets requested: "))
while tickets < 1 or tickets > total_tickets:
    tickets = eval(input("try again! Please enter a number from 1 to Ticket Availability: "))

person = 0
price = 0
for i in range(tickets):
    person += 1
    print("Enter the age of person", person, ':')
    age = eval(input())
    while age < 0 or age > 120 :
        age = eval(input("Try again! Enter your age(0-120):"))
    if 18 < age <= 24:
        price += 100
    elif 24 < age <= 32:
        price += 80
    elif 15 < age <= 18 or 45 < age <= 52:
        price += 15
    elif 3 < age <= 15 or 52 < age <= 83:
        price += 10
    elif 32 < age <= 45:
        price += 70
    else:
        price += 0
#-----------------------
print('-' * 20)
if tickets != 1:
    print(tickets, "tickets purchased\n")
else:
    print(tickets, "ticket purchased\n")
print("Price:", price)
#-----------------------
discount_rate = 0.15 #15%
border = 500
discount = 0
discounted_price = 0
if price > border :
    discount = price * discount_rate
    discounted_price = price - discount
    print("Discounted Price:", discounted_price)
