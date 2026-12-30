class Mobile:
     def __init__(self, pin):
        self.__pin = pin
        #self.__locked = True
     def unlock_phone(self,pin):
        if pin == self.__pin:
            self.__locked = False
            print("Phone unlocked")
        else:
            print("Incorrect pin")
     '''def verify_phone(self):
        if self.__locked:
            print("phine is locked")
        else:
            print("phone is unlocked")'''
     def change(self,old_pin,new_pin):
         def rule_pin(pin):
             if len(pin) == 4 and pin.isdigit():
                 return True
             else:
                    return False
         if old_pin == self.__pin:
             if rule_pin(new_pin):
                 self.__pin = new_pin
                 print("PIN CHANGED SUCCESSFULLY")
             else:
                 print("INVALID NEW PIN")
         else:
                print("INCORRECT PIN")

obj1 = Mobile("7723")
obj1.unlock_phone("7723")
obj1.change("7723","1207")
#obj1.verify_phone()
obj1.unlock_phone("1207")
#obj1.verify_phone()