# class Student:
#     def set_name(self, name):
#         self.name = name

#     def get_name(self):
#         return self.name

# jyotirmay = Student()
# jyotirmay.set_name("Jyotirmay Sarkar")

# # print(jyotirmay.name)
# # print(jyotirmay.get_name())
# # print(jyotirmay)

# class Rectangle:

#     def set_dimensions(self):
#         width = int(input("Enter width "))
#         height = int(input("Enter height "))
#         self.width = width
#         self.height = height
    
#     def __init__(self, height=0, width=0):
#         self.width = width
#         self.height = height

#     def area(self):
#         return self.width * self.height
    
#     def perimiter(self):
#         return 2 * (self.width + self.height)
    
# rec1 = Rectangle()
# rec1.set_dimensions()

# print(rec1.area())
# print(rec1.perimiter())

# rec2 = Rectangle(20,20)
# print(rec2.area())
# print(rec2.perimiter())

# Access modifiers

# public -> accessible everywhere eg: Rectangle class

# private -> accessible only inside class
# class ABC:
#    def __init__(self):
#       self.__private_attribute = None
    
#    def public_method(self):
#       print("Hello world")

#    def __private_method(self):
#       pass

# obj1 = ABC()
# obj1.public_method()
# print(obj1.__private_attribute)

# prtotected -> accessible only by sub classes

class ABC:
   def __init__(self):
      self._protected_attribute = None
      self.public_attribute = 10

   def _protected_method(self):
      print("It is protected")
   
   def public_method(self):
      print("Hello world")

   
   
obj1 = ABC()
print(obj1.public_attribute)
print(obj1._protected_attribute)
obj1._protected_method()



     
