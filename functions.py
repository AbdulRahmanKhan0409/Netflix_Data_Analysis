# def sum(a,b):
#     return a+b
# result= sum(3,4)
# print("sum;",result)
#
# result= sum(12,14)
# print("sum:",result)
#
# result= sum(43,56)
# print("sum:",result)
#

def show_menu():
    print("1.view book")
    print("2.Book Room")
    print("3,checkout")
    print("4,checkoutBill")
show_menu()

def greet(name):
    return f"hello {name}"
print(greet("world"))

def calculate_bill(room_price,days):
    return room_price*days
print(f"total bill is {calculate_bill(3000,3)}")
def calcuate_bill(room_price,days):
    return room_price/days
print(f"total bill is{calcuate_bill(3000,3)}")

def calcuate_bill(room_price,days):
    return room_price*days
bill= calcuate_bill(4000,6)
print(f"total bill for 6 days:,{bill}")

import math
def circle_calculate(radius):
    area=math.pi*radius**2
    circumferance = 2*math.pi*radius
    return area, circumferance

# get output
# radius= float(input("enter raduis of circul:"))
circle_calculate(3.6)
area,circle=circle_calculate(3.6)
print(f"area is {area}")
print(f"circumference is {circle}")

def numbers(a,b):
    return a+b
result=numbers(20,10)
print(f"numbers:",{result})

def show_mume():
    print("view book")
    print("book room")
    print("check room")
show_mume()

# def multiplication(a,b):
# result=multiplication(90,23)
# print(f"multiplication",{result})

def calculate_area_retangle(a,b,c):
    return a*b*c
result=calculate_area_retangle(10,20,30)
print(f"area of tringle",{result})

def check_number(num):
    if num > 0:
        return "positive"
    elif num < 0:
        return "negative"
    else:
        return "zero"
num1=int(input("enter first number"))
print(check_number(num1))

def sum_grades(*grades):
    return sum(grades)
print(sum_grades(45,46,65))



