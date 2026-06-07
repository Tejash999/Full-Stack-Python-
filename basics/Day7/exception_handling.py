# Exception handling in Python is done using try except blocks.
# the line in code that may raise an exception is placed in try block
# exception block is used when an exception is raised abc
# try block has pnly one except block but try block can have multiple error specific except blocks
try:
    a = int(input("Enter a number: "))
    print(a+5)
except ValueError:
    print("Enter only numbers.Try Again ")
except NameError:
    print("Name error occured")
except:
    print("abcdehjkl")

#finally: 
#print("Finally Block")