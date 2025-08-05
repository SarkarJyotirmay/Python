# # # class Parent:
# # #     def __init__(self):
# # #         print("This is parent class")
# # #         self.parent_attribute = "I am parent!"

# # # class Child(Parent):
# # #     def __init__(self):
# # #         super().__init__()
# # #         print("This is child class")
# # #         print(self.parent_attribute)

# # # obj1 = Child()
# # # print(obj1.parent_attribute)

# # # create a vehicle which has a fare  = seating_capacity * 100
# # # create a bus class that iherits vehicle class and has a fare of 10% more than vehicle as a maintainance
# # class Vehicle:
# #     def __init__(self, seating_cap):
# #         self.seating_capacity = seating_cap
# #         self.fare = self.seating_capacity * 100

# #     def get_fare(self):
# #         return self.fare
    
# # class Bus(Vehicle):
# #     def __init__(self, seating_capacity):
# #         super().__init__(seating_capacity)
    
# #     def get_fare(self):
# #         return int(self.fare + (self.fare*0.1))
    
# # bus1 = Bus(50)
# # print(bus1.get_fare())

# # vehicle1 = Vehicle(50)
# # print(vehicle1.get_fare())


# class Animal:
#     def speaks(self):
#         pass

# class Dog(Animal):
#     def speaks(self):
#         print("bark")

# class Cat(Animal):
#     def speaks(self):
#         print("meow") 

# class Cow(Animal):
#     def speaks(self):
#         print("humbaaaa")  

# dog =Dog() 
# cat =Cat() 
# cow =Cow() 

# dog.speaks()
# cat.speaks()
# cow.speaks()


# Method over loading

# Operator over loading

class ComplexNumber:
    def __init__(self, real, img):
        self.real = real
        self.img = img
    def __add__(self, other):
        return ComplexNumber(self.real + other.real, self.img + other.img)
    
    def __sub__(self, other):
        return ComplexNumber(self.real - other.real, self.img - other.img)
    
c1 = ComplexNumber(1,2)
c2 = ComplexNumber(3,4)
c3 = c1 + c2
print(c3.real)

c4 = c1-c2
print(c4.real)