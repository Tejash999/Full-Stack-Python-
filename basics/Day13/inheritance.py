#Inheritance: concept of child class gets the properties of a paent class
# child class can use  the attributes and methods of parent class
#existing methods can be overridded in the child class by defining the method in the same name in the child class 
# class Car:
#     brand = None
#     color = None
#     def get_details(self, brand, color):
#         self.brand = brand
#         self.color = color
#         print(self.brand)
#     def show(self):
#         print(f"BRAND: {self.brand}, COLOR: {self.color}")
        
# class EV(Car):
#     speed = None
#     def get_speed(self, speed):
#         self.speed = speed
#     def show(self):
#         print(f"BRAND: {self.brand}, COLOR: {self.color}, SPEED: {self.speed}")
# ev1= EV()
# ev1.get_details("Tesla", "White")
# ev1.get_speed("200 km/hr")

# print(ev1.brand)
# print(ev1.color)
# print(ev1.speed)

# create a Dog class and it inherits the animal class, attributes: name, age ,breed and methods: get_name(), make_sound(), Movement()
# [create 2 objects of each child class]
class Animal:
    name = None
    age = None 
    breed = None
    def get_name(self, name):
        self.name = name
    def make_sound(self, sound):
        self.sound = sound
    def movement(self, movement):
        self.movement = movement
    
class Dog(Animal):
        def show(self):
         print(f"NAME: {self.name}, SOUND: {self.sound}, MOVEMENT: {self.movement}")
    
dog1 = Dog()
dog1.get_name("Tommy")
dog1.make_sound("Woof")
dog1.movement("Run")
dog1.show()

dog2 = Dog()
dog2.get_name("Max")
dog2.make_sound("Bark")
dog2.movement("Walk")
dog2.show()
            
        


# create a fish class it inherits Animal class, attributes: name , methods: get_name(), fin_lenght(), depth_range()


class Fish(Animal):
    def fin_length(self, length):
        self.length = length
    def depth_range(self, depth):
        self.depth = depth
    def get_name(self, name):
        self.name = name
    def show(self):
        print(f"NAME: {self.name}, FIN LENGTH: {self.length}, DEPTH RANGE: {self.depth}")

fish1 = Fish()
fish1.get_name("Nemo")
fish1.fin_length("10 cm")
fish1.depth_range("5 m")
fish1.show()

fish2 = Fish()
fish2.get_name("Sharko")
fish2.fin_length("100 cm")
fish2.depth_range("50 m")
fish2.show()