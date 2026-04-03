a, b =10, 5


print("addition-----------------",a+b)
print("subtraction--------------",a-b)
print("multiplication--------------",a*b)
print("division--------------",a/b)#return quotient
print("modulus---------------",a%b)#return remaining
print("floor division---------",a//b) #return int(whole number)
print("exponent--------------",a**b)

#Assignment operators
x=5

a=5
a+=3 #a=a+3

b=5
b-=3 # b=b-3

c=5
c*=3 #c=c*3

d=5
d/=3 #d=d/3

e=5
e%=3 # e=e%3

f=5
f**=3 #f=f**3

g=5
g//=3#g=g//3



print("=-------------------",x)
print("+=-------------------",a)
print("-=-------------------",b)
print("*=--------------------",c)
print("/=--------------------",d)
print("%=--------------------",e)
print("**=--------------------",f)
print("//=--------------------",g)

#comparison operators :- return true or false
x=3

#                              LHS      RHS
print("and-------------------",x<5 and x<10)
print("or--------------------",x<5 or x<10)
print("not-------------------",not(x<5 and x<10))

#identity operatores :- return true or false
x=["apple", "banana"]
y=[12,14,16]
z=x

print(x is z)#return true because z is same object as x
print(x is not z)# return false because x is not the same object as y, even is the
print(x is not y)# return true because x is not the same object as y, even if the

#membership operators
x = ["apple","banana"]

print("bananaa"in x)

x = "Hello welcome to new world"

print("hello"in x) # presence
print("hello"not in x)# absence

a=["apple","banana"]
b=["apple","banana"]
print(a is b)

x = "Hello "
y = "".join(["He","llo"])
print(x is y) # true
print(x is y) # #===

#return true because a sequence with the value "banana" is in the list'''
#Bitwise operators

a = 2
b = 3

print("binary value of a -----------",bin(a))
print("Binary value of b --------------",bin(b))
print("and----------",a & b)
print("or------------",a | b)
print("xor------------",a^b)
print("binary value of ~a------------",bin(~a))
print("not-----------------------",~a)

x = 5
print("left shift ------------",x>>2)
print("right shift ------------",x << 2)

# creating a bytes object
binary_data = b"Hello,world!"
print(binary_data) #output:b'Hello,world!'

#creating bytes from a list af integers
byte_data = bytes([65,66,67,68]) #  ASCII values for A,B,C,D
print(byte_data) # output:b'ABCD'

# First Example: lists
a = ["apple","banana"]
b =["apple","banana"]
print(a is b) #output : false

#binary operator
a = 2
b = 3

print("binary value of a --------",bin(a))
print("binary value of b --------",bin(b))

#xor
print("XOR........",a^b)

#not
print("NOT.......",~a)

#left shift
x = 5
print("left shift......",x>>1)
print("left shift......",x>>2)

#Right shift
x=5
print("right shift.......",x<<1)
print("right shift........",x>>2)
