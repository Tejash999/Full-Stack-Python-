# Encapsulation is the concept of hiding the internal details of an object and only exposing a public interface to interact with it. This is achieved in Python using private attributes and methods.
# data hiding: restricting the access to attributes and methods from objects

class Login:
    __username = None
    __password = None
    
    def get_info(self, username, password):
        self.__username = username
        self.__password = password
    
    def show(self):
        print(f"Username: {self.__username}, Password: {self.__password}")
       
    def display(self):
        print("This is a private method")
        return self.show()

l1 = Login()
l1.get_info("admin", "1234")
l1.display()
# l1.show()