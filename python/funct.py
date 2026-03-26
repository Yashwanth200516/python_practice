class employee:
    def __init__(self,id,name):
        self.id=id
        self.name=name

    def greet(self):
        print(f"hello,my name is {self.name},my id is{self.id}")


employee1=employee(101,"ramesh")
employee2=employee(102,"suresh")

employee1.greet()
employee2.greet()
