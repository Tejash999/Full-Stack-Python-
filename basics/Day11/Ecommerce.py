# Ecommerce Program
# ask user register or login
# if register:
#        get username, password, usertype(buyer/seller) from user and save it to a file
# if login:
#        get username and password from user ,
#        check it the user input exists and password is correct (read file)
#        if user data is correct print Login sucess, get usertype from file
#           if usertype is buyer show two option 1. View products, 2. Buy product: 
#                 if option 1:show the product
#                 if option 2: get product name from file, if exists get quantity and print the price(product price * quantity)
#           if usertype is seller show two option 1. Add products 2. View myproducts:
#                 if the user choice is 1: get product name and price from user and save it to a file,  
#                 if option 2: read the file and print the product details of the product that he seller added

import json
def register(username, password):
    f = open("users_text.txt", "a")
    dict_user= {username: password}
    json_user = json.dumps(dict_user) #dict is converted to json string
    f.write(str(dict_user) )
    f.close()

def login(username, password):
    is_login = False
    f = open("users_text.txt", "r")
    a = f.read().split('-')
    for i in a:
        if i != "": #
         dict_i = json.loads(i) #json string is converted to dict
     
        if username in dict_i and dict_i.get('username') == password:
         is_login = True 
        break
    if is_login:
        print(" Login successful!")
        choice = input ("Enter your choice: 1. View products, 2. Buy product: ").strip()
        #for buyer 
        if choice == "1":
            def view_balance():
                try:
                     f = open("products.txt", "r")
                     data = f.read().split("-")
                     print("Available Products:")
                     for item in data:
                         if item != "":
                          product = json.loads(item)
                          print("Product:", product["name"], "| Price:", product["price"])
                     f.close()
                except:
                    print("No products available.")  
    # for seller
    elif choice == "2":
     def add_balance():
        product_name = input("Enter product name: ").strip()
        quantity = int(input("Enter quantity: "))

        try:
            f = open("products.txt", "r")
            data = f.read().split("-")
            found = False

            for item in data:
                if item != "":
                    product = json.loads(item)
                    if product["name"] == product_name:
                        total_price = product["price"] * quantity
                        print("Total price:", total_price)
                        found = True
                        break
            if not found:
                print("Product not found.")

            f.close()
        except:
            print("Error reading products.")

     add_balance()
    else:
     print("Invalid username or password.")
   

choice = input("register or login? (r/l): ").strip().lower()
username = input("Enter username: ").strip()
password = input("Enter password: ").strip()
if choice == "r":
        register(username, password)
elif choice == "l":
        login(username, password)

       
# {
#     "name": "John Doe",
#      "age": 30,
# "hobbies": ["reading", "swimming"] // json must have double quotes 
# }                                   // no commas at last data
       