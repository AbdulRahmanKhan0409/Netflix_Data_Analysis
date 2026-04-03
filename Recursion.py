def fib(n):
    if n ==0:
        return 0
    if n==1:
        return 1

    return fib(n-1)+fib(n-2)
num = int(input("Enter n"))
print("Fibonacci ({num})=",fib(num))

def fact(n):
    if n==0 or n==1:
        return 1
    return n* fact(n-1)
num=int(input("enter number"))
print("Factorial({n})=", fact(num))



