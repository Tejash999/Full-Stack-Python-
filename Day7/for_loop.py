#for loop

#iterable: list, tuple, string, set, dict
# a = ["1", "2", "3", "4", "5"]

#iteration: processs of repeating a block of code for a number of times from first inde to the last index of iterble
#iterator: used to perform iteration in iterable, it iS a variable that takes value one by one from the sequence 
# for iterator in iterable:
# statements

#1 iteration : i = 1 
#2 iteration : i = 2
# for i in a :
    # print("Hello, World!") 
    
#print("string", variable) : to print string and variable together
for i in range(1, 10):
    print(f"Hello {i} World!")




#print("string" + variable_with_string_data_type) : to print string and variable together, but variable should be in string data type
#print (f"string {variable}") : to print string and variable together, but variable should be in string data type

#print square numbers from 5 to 10
for i in range(5,10):
    print(f"Square of {i} is {i**2}")
    
#print all even numbers from 1 to 20    
for i in range(1,21):
    if i % 2 == 0:
        print(i)
        
# calculate the sum of number from 1 to 20
total = 0
for i in range (1,21):
    total += i
print(f"Sum of numbers from 1 to 20 is {total}")

# create a list of hobbies and print a sentence fror each hobby
hobbies = ["reading", "painting", "coding", "cooking"]
for reading in hobbies:
    print(f"i like reading comics.")
for painting in hobbies:
    print(f"i like painting landscapes.")
for coding in hobbies:
    print(f"i like coding.")
for cooking in hobbies:
    print(f"i like cooking.")
    
#a = "Programming" , count the number of vowels in the string
a = "Programming"
vowels = "aeiouAEIOU"
count = 0
for char in a:
    if char in vowels:
        count += 1
print(f"Number of vowels in '{a}' is {count}")