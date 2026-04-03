class Student:
    def __inti__(self): #default constr
        pass

    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
        print("Adding new student in database")

s1= Student("Karan",97)
print(s1.name,s1.marks)






