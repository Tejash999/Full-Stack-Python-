users_credentials = {       #dictioanry for user credentisals 
    "user1": "password123",
    "user2": "pass456",
    "user3": "secure789"
}
users_balance = {     # dictionary for user balance 
    "user1": 1000,
    "user2": 1500,
    "user3": 2000
}


print(" MINDRISERS BANKING SYSTEM")  #welcome message 


username = input("Enter your username: ").strip()  #user input for username and pasword 
password = input("Enter your password: ").strip()

if username in users_credentials and users_credentials[username] == password: #checking if the username and password are correct 
    print(f"\n Login Success! Welcome {username}") 
    
    while True: # Loop for banking operations provided with options 
        print("Please choose an option:")
        print("1. View Balance")
        print("2. Add Balance")
        print("3. Withdraw Balance")
        print("-" * 40)
        
        # choices for banking operations 
        choice = input("Enter your choice: ").strip()
        
        if choice == "1":  # choice 1 
            print(f"\nYour Current Balance: ${users_balance[username]:.2f}")
        
        
        elif choice == "2": # choice 2 
            try:
                amount = float(input("Enter amount to add: $"))
                if amount > 0:
                    users_balance[username] += amount
                    print(f" ${amount:.2f} added successfully!")
                    print(f"New Balance: ${users_balance[username]:.2f}")
                else:
                    print("✗ Please enter a positive amount.")
            except ValueError:
                print("Invalid input. Please enter a valid number.")
        
        
        elif choice == "3":
            try:
                amount = float(input("Enter amount to withdraw: $"))
                if amount > 0:
                    if amount <= users_balance[username]:
                        users_balance[username] -= amount
                        print(f"✓ ${amount:.2f} withdrawn successfully!")
                        print(f"Remaining Balance: ${users_balance[username]:.2f}")
                    else:
                        print(f"✗ Insufficient balance! Your balance is ${users_balance[username]:.2f}")
                else:
                    print("✗ Please enter a positive amount.")
            except ValueError:
                print("✗ Invalid input. Please enter a valid number.")
        
        else:
            print("✗ Invalid choice. Please enter 1, 2, or 3.")
        
        continue_choice = input("\nDo you want to continue? (yes/no): ").strip().lower()
        if continue_choice != "yes" and continue_choice != "y":
            print("\nThank you for using our banking system. Goodbye!")
            break

else:
    print("✗ Login Failed! Invalid username or password.")
