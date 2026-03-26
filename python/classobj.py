#defining class and objects
"""class mobile:
    def __init__(self,brand,rom,ram="unknown"):
        self.brand=brand
        self.rom=rom
        self.ram=ram

    def buy(self):
        print(f"{self.brand} new mobile with {self.rom} GB storage")

oppo=mobile("oppo",256,8)
vivo=mobile("vivo",128)
oppo.buy()
vivo.buy()
print(vivo.ram) """





class student:
    def __init__(self,name,marks,dob):
        self.name=name  #public can be accessed any where
        self._marks=marks  #protected can only accessed with same class and child class
        self.__dob=dob  #private can only access within the class

    def display_info(self):
        print(f"{self.name} marks is {self._marks}")
        print(self._marks)
        print(self.__dob)


student1=student("yashu",50,2005)
student1.name="priya"
student1.__dob=2004
student1._marks=78
student1.display_info()
student2=student("sita",45,2006)
student2.display_info()


print(student1.name)
