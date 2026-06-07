# Function: A block of code that performs a specific task. It can take inputs. Just like variables, instead of values, block of codes are defined in the function
# #task specific
# # remove duplicate lines of code 
# def function_name():
#     print('This is a function')
#     print('This is a function 2')
#     print('This is a function 3')



# function_name() #calling the function

#create a add function
#print addition of two numbers

# def add():
#     a = 10
#     b = 15
#     print(a+b)
# add()

#parameters and arguments

# def add(a): #parameters: variables placed inside the parenthesis during function definition
#     print(a+15)
# add(15) #arguments: placed inside the parenthesesis during function call

# def add (a, b):
#     print(a+b)
#     add(2,3)


#Types of arguments
# def intro():
#     name = input('Enter your name: ')
#     age = input('Enter your age: ')
#     address = input('Enter your address: ')
#     print(f'My name is {name}, I am {age} years old and I live in {address}')
# intro()

#Positional Arguments: values should be passed in the same order as parameters 
# def intro(name, age, address):
#     print(f'''Name: {name}
#           Age: {age}
#           Address: {address}''')
# # intro('John', 25, '123 Main St')

# #Keyword Arguments: Values are passed with the paramter name, order does not matter
# intro(age=25, name='John', address='123 Main St')

# #default arugments: if no value is passed during funciton call, default value will be used 
# def intro(name, age=0, address=None):
#     print(f'''Name: {name}
#           Age: {age}
#           Address: {address}''')
#     intro()
# function_name()
#create a function introduction 
#name , age, address variables
# print out the introduction 

#Args: * is used to define args, it takes multiple data in the form of tuple datatype
# def add(a,b,c, d):
#     print(a+b+c+d)
    
# add(1,2,3,4)

# def add(*args):
#     print(args)
# add(1,2,3,4,4,5,6,7,8,9)

def add(*args):
    sum=0
    for i in args:
        sum+=i
    print(sum)
add(1,2,3,4,4,5,6,7,8,9)

