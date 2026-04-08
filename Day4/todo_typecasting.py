#create a list of animals, change a data in the list
animals = ['cat', 'dog', 'rabbit', 'hamster']
print(animals)
animals[2] = "parrot"
print(animals)

#create a tuple of fruit, change a data in the tuple
fruits = ('apple', 'banana', 'orange', 'grape')
print(fruits)
# to Convert tuple to list, we have to:
fruits_list = list(fruits)
# then , we can modify the element
fruits_list[2] = 'mango'
#reverting to tuple
fruits = tuple(fruits_list)
print("Updated tuple:", fruits)

#create a dictionary of username and check if the name give by user exist as key
users = { "tejash": "admin", "shaswat": "dev", "tom": "tester"}

check = input ("Enter username:")

if check in users:
    print("exists")
else:
    print("doesn't exist")

# create a dictionary of username and check if Sita exists as a value 
users = {"u1": "tejash", "u2": "shaswat", "u3": "mindrisers", "u4": "sita"}
check = "sita"
if check in users.values():
    print("sita exists")
else :
    print("sita doesn't exist")
    
# convert "12345" into string
n = 12345
s = str(n)
print(s)        
print(type(s))  

# a = ['h','e','l','l','o'] check if a data exists or not in the list
a = ['h','e','l','l','o']
print('h' in a) 

#convert "12345" into string
n =12345
s=str(n)
print(type(s))

# print the reverse of a and b using negetive index
a = "mindrisers"
print(a[::-1])
b = "12345"
print(b[::-1])