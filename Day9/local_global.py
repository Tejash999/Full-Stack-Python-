#add 2 numbers and multiply 2 numbers using functions
# def add(a, b):
#     return a + b
# def multiply(a, b):
#     return a * b
# num1 = 10
# num2 = 5
# print(f'Addition of {num1} and {num2} is: {add(num1, num2)}')
# print(f'Multiplication of {num1} and {num2} is: {multiply(num1, num2)}')

#add 2 numbers and multiply by 2
# x = 10 #x is a global variable, it can be accessed inside and outside the function, it can be modified inside the function, it can be modified outside the function
# def add(a,b):
#     c = a+b #c is a local variable, it can only be accessed inside the function, it cannot be accessed outside the function
#     print(c)
#     return c #return is used to return a value from a function, it can be used to return any data type, it can be used to return multiple values, it can be used to return a function, it can be used to return a lambda function, it can be used to return a class, it can be used to return an object, it can be used to return a module, it can be used to return a package, it can be used to return a generator, it can be used to return a coroutine, it can be used to return an async function, it can be used to return an async generator, it can be used to return an async coroutine
# y =add(5, 10)
# print(y*2)


# return: returns the value to the function call by default return none, also ends the function
x = 10 #x is a global variable, it can be accessed inside and outside the function, it can be modified inside the function, it can be modified outside the function
def add(a,b):
    global x  #global is used to access a global variable inside a function, it can be used to modify a global variable inside a function, it can be used to create a global variable inside a function
   
   
    x +=(a+b) 
    return x
    # return c #return is used to return a value from a function, it can be used to return any data type, it can be used to return multiple values, it can be used to return a function, it can be used to return a lambda function, it can be used to return a class, it can be used to return an object, it can be used to return a module, it can be used to return a package, it can be used to return a generator, it can be used to return a coroutine, it can be used to return an async function, it can be used to return an async generator, it can be used to return an async coroutine
y =add(5, 10)
print(y*2)

#banking program
#ask user register or login
#if register:
# get username and password from user and save it to a file {username:password}
#if login:
#get username and password from user,

# check it the user input exists and match the content in the file 
#create a dictionary with username as key and password as value
#create a dictionary with username as key and initial_balance as value
#get user username and password
#if user data is correct print login success (show two options:1. view balance, 2. add balance, 3. withdraw )
#if option 1: show the user balance
#if option 2: get balance to add then add the entered balance with initial balance
#if option 3: get balance to withdraw , check if the amount is lower than initial balance then subtract the entered balance with initial balance, if no print out a statement
#if entered anything except 1,2,3 print out statement
#if user data is incorrect print out statement









