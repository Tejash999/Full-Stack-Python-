# pillars of OOP 
# 1. Encapsulation
# 2. Abstraction
# 3. Inheritance
# 4. Polymorphism
# different class, same method name, works differently according to the object
#same method but work different according to the object
a = 5 #class integer 
b = 10 

x = "a" #class string 
y = "ball"

print(a.__add__(b)) #__add__ method in a int class 
print(x.__add__(y)) # __add__ method in string class

class Dog:
    def move(self):
        print("Dog is running")

class Bird:
    def move(self):
        print("Bird is flying")

class Fish:
    def move(self):
        print("Fish is swimming")

d1 = Dog()
b1 = Bird()
f1 = Fish()

d1.move()
b1.move()
f1.move()