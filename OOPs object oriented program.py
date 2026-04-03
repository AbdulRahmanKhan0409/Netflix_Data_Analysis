class car:
    wheel =4

    def __init__(self,brand,colour):
        self.brand = brand
        self.colour = colour
    def start(self):
        print(f"{self.colour} {self.brand} started")

car1= car("Toyota","red")
car2= car("Honda","blue")
car3= car("Audi","black")
car4= car("BMW","yellow")


print(car1.brand)
car1.start()
print(car2.brand)
car2.start()
print(car2.brand)
car3.start()
print(car4.brand)
car4.start()

