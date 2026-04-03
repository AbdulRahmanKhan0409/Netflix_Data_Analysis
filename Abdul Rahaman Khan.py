# x=5
# print(type(x))
#
# x="pyton is fun"
# print(type(x))
#
# x=0.5
# print(type(x))
#
# a=5
# b=7
# print(a+b,a-b,a*b,a/b,a//b,a**b,a%b)
#
#
# a=10
# b=9
# print(a==b,a!=b,a>=b,a<=b,a<b,a>b)
#
# a=0
# b=1
#
# print(a&b)
#
#

# m=8
# if m > 0:
#     print("number is positive")
# else:
#     print("number is negetive")
#

def sum_grades(*grades):
    return sum(grades)
print(sum_grades(45,46,65))

# print("Hello Worls")
# print("loweer case")
# text= "HELLO WORLD"

def math_grades(*grades):
    return max(grades)
print(math_grades(45,46,65))

def math_grades(*grades):
    return min(grades)
print(math_grades(45,46,65))

def math_grades(*grades):
    return len(grades)
print(math_grades(45,46,65))

