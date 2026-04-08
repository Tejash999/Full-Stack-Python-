# Banking Program
# ask user register or login
# if register:
#        get username and password from user and save it to a file {"username":"password"}
# if login:
#        get username and password from user ,
#        check it the user input exists and password is correct (read file)
#        if user data is correct print Login sucess
#           show two option 1. View Balance, 2. Add balance, 3. Withdraw
#             if option 1: show the user balance from file
#             if option 2: get amount to add then add the enter balance with initial balance and store it in a file and print it out
#             if entered any options except 1 2 3: print statement
#        if user data is incorrect print out statement

# function , loops implement





FILE_NAME = "users.txt"


# load data from file
def load_data():
    data = {}
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                username, password, balance = line.strip().split(",")
                data[username] = {
                    "password": password,
                    "balance": float(balance)
                }
    except FileNotFoundError:
        pass
    return data


# save data to file
def save_data(data):
    with open(FILE_NAME, "w") as file:
        for username in data:
            password = data[username]["password"]
            balance = data[username]["balance"]
            file.write(f"{username},{password},{balance}\n")


# register
def register():
    data = load_data()
    
    username = input("Enter username: ").strip()
    if username in data:
        print("Username already exists.")
        return
    
    password = input("Enter password: ").strip()
    
    data[username] = {
        "password": password,
        "balance": 0
    }
    
    save_data(data)
    print(" Registration successful!")


# login
def login():
    data = load_data()
    
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()
    
    if username in data and data[username]["password"] == password:
        print(" Login successful!")
        return username
    else:
        print(" Invalid credentials.")
        return None




