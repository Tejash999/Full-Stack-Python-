# oop: Object Oriented Programming
# code using objects and classes

#class class_name:
#attribute: a is the attribute
#a = 10
#methods: a function defined in a class is termed method 
#def add()

# class Car:
#     brand = None #attributes
#     color = None
    
#     def get_details(self, brand, color): #a function defined inside a class is termed method 
#         self.brand = brand
#         self.color = color
#         print(brand)
        
#     def show(self): #self gets the current object name
#         print(f"BRAND: {self.brand}, COLOR: {self.color}")
    
# c1 = Car() #objects of the car class
# # print(c1.brand)
# # print(c1.color)

# # c2 = Car()
# # print(c2.brand)
# # print(c2.color)

# # c2.model = "Corolla"
# # print(c2.model)

# #calling attributes
# c1.brand = "Honda"
# c1.get_details("Honda", "Red")
# c1.show()


# c2 = Car()
# c2.get_details("Toyota", "Blue")
# c2.show()

# a = "this is a string"
# print(type(a))
# print(a.capitalize()) #capitalize is a method of string class
# print(a.lower()) #lower is a method of string class

# class str:
#     def capitalizer(self):
#         pass
#     def lowerrizer(self):
#         pass
    

# #name is class variable: it is a static data and all objects name attributes has name
# #brand and color is an instance variable: it depends on the object and each object can have different value for brand and color
# #inheritance 

# #class vehicle:

#  create a class called animal with attributes species, age and methods make_sound(), movement() and create two objects of the class and call the methods.

class Animal:
    species = None
    age = None
    def make_sound(self, sound):
     print(f"The {self.species} makes a {sound} sound.")
     
    def movement(self, movement_type):
        print(f"The {self.species} moves by {movement_type}.")
    
a1 = Animal()
a1.species = "Leopard"
a1.age = 13
a1.make_sound("roar")
a1.movement("runs")

a2 = Animal()
a2.species = "Dog"
a2.age = 10
a2.make_sound("bark")
a2.movement("walks")

#constructor: it is a special method that is automatically called when an object of the class is created. It is used to initialize the attributes of the class. The name of the constructor method is __init__().
class Animal:
    def __init__(self, species, age):
        self.species = species
        self.age = age
    
    def make_sound(self):
     print(f"Animal sound.")
     
    def movement(self, movement_type):
        print(f"The {self.species} moves by {movement_type}.")
        
a1 = Animal("Leopard", 13)
a1.make_sound("roar")
a1.movement("runs")
