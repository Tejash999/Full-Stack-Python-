#loop : a block of code that is repeated until a certain condition is met
#while loop: loop conditional, if condition meet loop start 
# after th eexecution of all the statement in while block the while condition is checked again , if it is still true 
# a = 0
# b = 3
# while a < b:
#     print("hello")
#     a+=1
#     print("loop end ")

#continue statement: it is used to skip the current iteration of the loop and move to the next iteration 
#break statemetn: it is used to terminate the loop 
# a = 0
# b = 3
# while a < b:
#     print("hello")
#     if a ==2:
#         break
#     a+=1
    
# print("loop end ")

# a = 0
# b = 3
# while a < b:
#    print("hello")
#    if a ==1:
#         continue
# a +=1    
# print("loop end ")

# # to stop the loop
# a = 0
# b = 3
# while a < b:
# #  use the increment before the continue
#     a +=1 
#     if a == 1:
#         continue 
#     print("hello")
# print("loop end ")

# implement loop in  Calculator:
# define num1, num2, operator(+,-,*,/)
# if operator +, add two number
# if operator -, subtract two number
# if operator *, multiply two number
# if operator /, divide two number
while True:
    num1 = float(input("enter first number: "))
    num2 = float(input("enter second number: ")) 
    op = input ( "enter operator(+,-,*,/):  ")
    while True:
        if op == "+":
            print("Result:", num1 + num2)
        elif op== "-":
            print("Result:", num1 - num2)
        elif op == "*":
            print("Result:", num1 * num2)
        elif op== "/":
            if num2 != 0:
                print("Result:", num1 / num2)
            else:
                print("Error: Division by zero!")
        else:
            print("Invalid operator!")
        break
    
    choice = input("Do you want to continue? (yes/no): ")
    if choice != "yes":
        print("Calculator exiting...")
        break
 
 







#for loop: for loop is used to iterate over a sequence (list, tuple, string) or other iterable objects.

