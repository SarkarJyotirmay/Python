class Car:
    def __init__(self,brand, model, factory):
        self.__brand = brand
        self.model = model
        self.__factory = factory
        
    def get_full_name (self):
        return f"{self.brand} -> {self.model}"
    
    def get_brand(self):
        return self.__brand
    
    def set_brand(self, brand):
        self.__brand = brand
    
    def get_fuel_type(self):
        return "Fossil fuel"
    
    @staticmethod
    def get_description():
        return "Cars has 4 wheels"
    
    def __getattribute__(self, name):
        if name == "get_description":
            raise AttributeError("This method is only accessible to class not object")
        return super().__getattribute__(name)
    
    @property
    def factory(self):
        return self.__factory
    
    

car1 = Car("Tata", "Harrier", "Rajasthan")

# print(car1.get_full_name(), car1.brand, car1.model)

#! Inheritance
class ElectricCar(Car):
    def __init__(self, brand, model, factory, battery_size):
        super().__init__(brand, model, factory)
        self.battery_size = battery_size
        
    def get_fuel_type(self):
        return "Re-usable fuel"

modelY = ElectricCar("Tesla", "Model Y", "Mumbai", "100 kWH")
# print(modelY.brand, modelY.model, modelY.battery_size, modelY.get_full_name())

#! Encapsulation of car -> make brand private and create getter and setter method 
nexon = ElectricCar("Tata", "Nexon EV", "Gujarat", "120 kWH")
# print(nexon.get_brand())
nexon.set_brand("Mahindra")
# print(nexon.get_brand())
# print(nexon.__brand) # will thor exception

#! Polymorphysm -> create a method get_fuel_type in both car and ElectricCar classes that returns fuel_type 
# print(car1.get_fuel_type())
# print(nexon.get_fuel_type())

#! Static method -> create a static method that returns general description of a car
print(Car.get_description())
# print(nexon.get_description()) # will throw exception

#! Decorator -> create a new property and make that read-only
# print(modelY.factory)
# modelY.factory = "Kolkata" # expecting excemtion
# print(modelY.factory)



        
    