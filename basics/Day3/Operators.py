# #Arithmetic Operators: mathematical operations
# a = 10
# b = 3

# print(a+b)

# #Subtraction
# print(a-b)
# #Multiplication 
# print(a*b)
# #Division 
# print(a/b)
# #Modulus 
# print(a%b)
# #Exponentiation
# print(a**b)
# #Floor Division
# print(a//b)

# #assignment operators: used to assign values to variables
# x=10
# #add and assign 
# x+=5 
# print(x)
# #subtract and assign 
# x-=5 # x = x-5
# print
# #multiply and assign 
# x*=5 
# print(x)
# #divide and assign
# x/=5
# print(x)
# #modulus and assign
# x%=5
# print(x)
# #exponentiation and assign
# x**=5
# print(x)
# #floor division and assign
# x//=5
# print(x)

#Comparison Operators: used to compare values and return a boolean result
# equal to == [if two values are equal, return true else false]
a = 10
b = 20
# print(a==b)

# # not equal to != [if two values are not equal, return true else false]
# print(a!=b)

# # greater than > [if left value is greater than right value, return true else false]
# print(a>b)  

# #less than < [if left value is less than right value, return true else false]
# print(a<b)  
#  #greater than or equal to >= [if left value is greater than or equal to right value, return true else false]
# print(a>=b)
# #less than or equal to <= [if left value is less than or equal to right value, return true else false]
# print(a<=b)

#Logical Operators: used to combine multiple conditions and return a boolean result
# and [if both conditions are true, return true else false]
# and [condition1=true and condition2=true, return true else false]
# a = 10
# b = 15
# c = 5
# print (a>b and a>c)     # true and true = true
# #OR [if at least one condition is true, return true else false]
# print(a>b or a>c)      # true or true = true
# #NOT [inverts the boolean data type]
# print(not(a>b))

#membership operators: used to test if a value is present in a sequence (list, tuple, string)
# seq = "Membership"
# print('z' in seq)  # false

my_list = ["Membership", "Operators", "Typecasting", "if", "sequence"]
# print("Typecasting" in my_list)  # true

# my_list = [1, 2, 3, 4, 5]
# print(3 in seq )    # true
 
 #not in [if a value is not present in a sequence, return true else false]
print("Python" not in my_list)    
print("Membership" not in my_list)

#Identity Operators: used to compare the memory location of two objects
a = 10
b = 10 #memory location of a and b is same because they are immutable data types

print(id(a))
print(id(b))

# is (true if same object )
print(a is b)

#is not (true if different objects )
print (a is not b)
 
# a = [1, 2, 3]
# b = [1, 2, 3]

# print(a is b)        
# print(a is not b)    