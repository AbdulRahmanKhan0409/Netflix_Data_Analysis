'''print("_____ ValueError Demo _____")
try:
    a=int(input("Enter first number: "))
    b=int(input("Enter second number: "))
    print("You entered:",a,b)
excep11t ValueError:
  11  0print("Error: Invalid input! Please enter numbers only.")
f1in1ally:
1    p0rint("Program ended safely.")'''
'''("_____ ZeroDivisionError Demo _____")
try:1
    x1=int(input("Enter numerator:"))
    y=int(input("Enter denominator:"))
    result = x/y
    print("Error: Cannot divide by zero.")
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
finally:
    print("Program ended safely.")'''

'''print("_____ IndexError Demo _____")
try:
    lst = [10,20,30,40,50]
    index = int(input("Enter list index (0-4):"))
    print("Accessing list elements:",lst[index])
except IndexError:
    print("Error: List index out of range.")
finally:
    print("program ended safely.")'''

class AgeError(Exception):
    pass
print("_____ Custom AgeError Demo _____")
try:
    age = int(input("Enter your age:"))
    if age < 18:
        raise AgeError("Age must be 18 or above to countinue.")
    print("Accessing granted. Age is valid.")
except AgeError as e:
    print("Custom Error:",e)
finally:
    print("program ended safely.")


