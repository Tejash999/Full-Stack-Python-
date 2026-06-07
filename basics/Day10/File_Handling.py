#file handlin

#open the file
# open("file1.txt",mode) 

#close the file
#file.close()



#read data from the file('r'): file must exist
# f = open("C:\\Users\\USER\\OneDrive\\Desktop\\file1.txt","r") #open the file in read mode
# a = f.read()
# print(a)

#write: can write data in the file, overwrite: remove existing / pervious data
# f = open('C:\\Users\\USER\\OneDrive\\Desktop\\P_python\\Day10\\file1.txt','w') #open the file in write mode
# f.write("Hello, World!") #write data to the file
# f.close() #close the file

#append('a'):write data in the file, add the data at the end of the previous data , if a file with the given name does not exists in the same location
f = open('C:\\Users\\USER\\OneDrive\\Desktop\\P_python\\Day10\\file1.txt','a') #open the file in append mode
f.write("\nWelcome to Python programming!") #append data to the file
f.close()

import os 
os.remove('Day10\\file1.txt') #delete the file


