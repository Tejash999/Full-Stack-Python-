#Typecasting is the process of converting one data type to another data type. In Python, we can use built-in functions to perform typecasting.
 
# a = 15564
# print(type(a))

# b=str(a)
# print(type(b))

# c= int(b)
# print(type(c))

# d = float(a)
# print(type(d))
 

# #convert to list
# a = "Hello"
# b = list(a)
# print(b);

# #convert to tuple
# c = tuple(b)
# print(c)

# #convert to set()
# d = set(a)
# print (d)

# #dictinary is a collection of key-value pairs. We can convert a list of tuples to a dictionary using the dict() function.
# e = [("name", "John"), ("age", 30), ("city", "New York")]
# e= dict(d)
# print(e)


# convert "12345" into string
f = "12345"
g = str(f)
print(type(g))




# convert "abcde" into integer
# h = "abcde"
# i = int(h)
# print(type(i))
# a = ['h','e','l','l','o'] #check if a data exists or not in the list
# print('h' in a) #True


#Indexing: we use the index of the characters or data to get the data (index start from 0)
# a = "mindrisers"
# # m = 0
# # i = 1
# # n = 2
# # d = 3
# #...
# print (a[4])


# a = "I am ( learning"
# print(a[5])
# b = ['index', 'value', 'data', 'type', 'get']
# print(b[4])

#reverse indexing: we use negative index to get the data from the end of the string or list (index start from -1)
#print(a[-1])

# x = {1: "one", 2: "two", 3: "three", 4 : "four"}
# print(x[3]) 

#Slicing is a technique to get a substring or sublist from a string or list. We can use the slicing operator [start:stop:step] to perform slicing.
# a = "mindrisers"
# #a[start_index:stop_index+1]
# print(a[2:6]) #n, d, r, i

a = "I am ( learning"
b = ['index', 'the', 'character', 'data', 'get', 'data']
#updating can be done in list and tuple
# print (b[4])
# b[4]= "editing"
# print(b[4])
# print(b)

b[1:3] = "slicing", "essential "
print (b)
#to print learn
# print (a[:11:2])


# b = ['index', 'the', 'character', 'data', 'get', 'data']

# #print the character data from b 
# print(b[2])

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

#create a dictionary of username, name as a key and ram as a value
# username = {"Ram": "food"}
# print(username)





