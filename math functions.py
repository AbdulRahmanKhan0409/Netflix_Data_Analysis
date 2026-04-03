# from asyncio.unix_events import can_use_pidfd
# from unittest import case

print(abs(-7.25))
print(round(3.7))
print(min(5,2,8))
print(pow(2,3))

import math
print(math.ceil(1.4))
print(math.floor(1.4))
print(math.sqrt(16))
print(math.pi)

'''matchcase syntax;
match subject:
case pattern1:
    #block 1
are patterns2
    #block 2 
case:
    default.    

 '''
"""
def hotel_menu(choice,days,guest_name):
    rates = {1:100,2:150,3:250} #per night
    match choice:
        case 1:
            total = rates[1]*days
            return f"{guest_name},standard room booked for{days} days:${total}"
        case 2:
            total = rates[2]*days
            return f"{guest_name},deluxe room booked for{days} days:${total}"
        case 3:
            total = rates[3]*days
            return f"{guest_name},suit booked for{days} days:${total}"
        case 4:
            total = ("Thank You For Visiting Hotal Luxe!")
            return None
        case 5:
            return "invalid option.choos 1-4."

print("Welcome to Hotel Luxe")
print("1: standard ($100/days), 2: deluxe ($150/days), 3: suit ($250/days),4: Exit")
while True:
    user_choice = int(input("Room choice:"))
    if user_choice == 4:
        print("Goodbye!")
        break
    guest_name = input("Guest name:")
    days = int(input("Days:"))
    result = hotel_menu(user_choice,days,guest_name)
    if result:
        print(result)"""


def calculate(op,a,b):
    match op:
        case '+':
            return a+b
        case '-':
            return a-b
        case '*':
            return a*b
        case 4:
            return "invalid option.choos 1-3"


print(calculate('-',4,5))







