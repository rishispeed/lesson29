class Student:
    __stdaddress= "ABC"
    def __init__(self,name,age):
        self.__name=name
        self.__age=age
    
    def display(self):
        print("age",self.__age,"name",self.__name)
        print("address",Student.__stdaddress)
        print("this is private and have limited access")

std1=Student('Daniel',12,)

std1.display()