a= 3
b= 20
if a>b:
    print("a is greter than b:",a)
print("outside the function")

#short hand if
a= 200
b= 33
if a>b: print("a is greater than b")

#els statement
a= 33
b= 20
if b>a:
    print("b is greater than a")
else:
    print("a is greater than b:",a)
print("outside the statements")

#elself statement : can be 'n' no times
a= 288
b= 288
if b>a:
    print("b>a:",b)
elif a==b:
    print ("a and b are equala:",a,b)
else:
    print ("a>b:",a)
print ("outside if,else,elif statement")

#nested if
x = 11

if x> 10:
    print("above ten")
    if x>20:
        print("and also above 20!")
    else:
        print("but not above 2.")

print("outside the nested if")

#using pass
a=20
b=200
if b>a:
    pass

#A while loop repeats a block of code as long as a condition is true.
#while
'''a = 20
b = 200

while a>b:'''