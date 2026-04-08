class Account:
    username = None
    def get_info(self, username, acc_number, acc_balance):
        self.username = username
        self.__acc_number = acc_number      # private
        self.__acc_balance = acc_balance    # private

    def __show(self):   # private method
        print("Account Number:", self.__acc_number)
        print("Account Balance:", self.__acc_balance)

    def display(self):
        print("Username:", self.username)
        self.__show()   # calling private method


# Creating object
acc1 = Account()

# Setting values
acc1.get_info("Tejash", 12345678, 1000000)

# Displaying info
acc1.display()