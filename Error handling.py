class AgeError(Exception):
    pass

try:
    print("_____ERROR HANDILING DEMO PROGRAM_____")

    # 1. value error and typeerror example
    a = int(input("Enter First Number"))
    b = int(input("Enter Second number"))

    # 2. zerodivisionerror example
    result = a/b
    print("division result:",result)

    # 3. list index error example
    lst = [10,20,30]
    print("accessing list element:,lst[5]")

    # 4. file handling error example
    f = open("sample.txt","r")
    print(f.read())
    f.close()

     # 5. raising an exception
     Age = int(input("Enter your age:"))
     if Age < 18:
        raise AgeError("age must be 18 or above to continue")

    except ZeroDivisionError:
        print("error: cannot divide by zero")

    except ValueError:
        print("error: invalid input! please enter numbers only")

    except IndexError:
        print("error: list index out of range")

    except FileNotFoundError:
        print("error: file not found")

    except AgeError as e:
        print("customer Error:",e)

    except Exception as e:
       print("General Error:",e)

    else:
     # exeutes only if no exception occurs
       print("program executed successfully without any error")
finally:
#Always executes
print("finally block executed program ended safely.")



