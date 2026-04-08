 #dictioanry for user credentisals 
users_credentials = {
    "user1": "password123",
    "user2": "pass456",
    "user3": "secure789"
}
# dictionary for user balance 
users_balance = {
    "user1": 1000,
    "user2": 1500,
    "user3": 2000
}

# function for login
def login():
    username = input("Enter your username: ").strip()
    password = input("Enter your password: ").strip()
    
    if username in users_credentials and users_credentials[username] == password:
        print(f"\nLogin Successful! Welcome {username}")
        return username
    else:
        print("✗ Invalid username or password.")
        return None


# function to view balance
def view_balance(username):
    print(f"\nYour Balance: ${users_balance[username]:.2f}")


# function to add balance
def add_balance(username):
    try:
        amount = float(input("Enter amount to add: $"))
        if amount > 0:
            users_balance[username] += amount
            print(f"✓ ${amount:.2f} added successfully!")
        else:
            print("✗ Enter a positive amount.")
    except ValueError:
        print("✗ Invalid input.")


# function to withdraw balance
def withdraw_balance(username):
    try:
        amount = float(input("Enter amount to withdraw: $"))
        if amount > 0:
            if amount <= users_balance[username]:
                users_balance[username] -= amount
                print(f" ${amount:.2f} withdrawn successfully!")
            else:
                print(" Insufficient balance.")
        else:
            print(" Enter a positive amount.")
    except ValueError:
        print(" Invalid input.")


# main banking system
def banking_system():
    print("MINDRISERS BANKING SYSTEM")
    
    user = login()
    if not user:
        return
    
    while True:
        print("\n1. View Balance")
        print("2. Add Balance")
        print("3. Withdraw Balance")
        
        choice = input("Enter your choice: ").strip()
        
        if choice == "1":
            view_balance(user)
        elif choice == "2":
            add_balance(user)
        elif choice == "3":
            withdraw_balance(user)
        else:
            print("Invalid choice.")
        
        cont = input("Continue? (yes/no): ").lower()
        if cont != "yes" and cont != "y":
            print("Thank you! Goodbye.")
            break


banking_system()

