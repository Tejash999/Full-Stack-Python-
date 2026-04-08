#Abstraction: data hiding, only showing important details and hiding complex details/ events complex details/ events from user 

class Bike:
    clutch = False 
    acc = False
    gear = False 
    brake = False 
    key = False
    def start(self, clutch, key, acc):
         self.clutch = clutch
         self.key = key
         self.acc = acc
         
         print("Bike start")
         
b1 = Bike()
b1.start(True, True, True)

# create a class account, attribute: username ,acc_number, acc_balance, methods: get_info/constructor, show(), 
# acc_number, acc_balance, show() must be private
# create a object
