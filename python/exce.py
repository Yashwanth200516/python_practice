class AdultException():
    pass

class person():
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def minor_age(self):
        try:
            if self.age>18:
                print("you are major")
            else:
                raise Exception("not an adult")
            
        except Exception as e:
            print(e)

p=person("yashu",20)
person.minor_age(10)