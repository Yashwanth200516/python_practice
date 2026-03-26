class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def avg(self):
        total=0
        count=0
        for i in self.marks:
            total=total+i
            count+=1
        average=total/count
        return average
            
    def grade(self):
        if self.avg()>=80:
            return "A"
        elif self.avg()>=60:
            return "B"
        else:
            return "C"
        
    def highest_marks(self):
        high=self.marks[0]
        for i in self.marks:
            if i>high:
                high=i
        return high
    
    def pass_or_fail(self):
        for i in self.marks:
            if i<35:
                return "Fail"
            
            return "pass"
        
    def result(self):
        print(f"name:{self.name}")
        print(f"average:{self.avg()}")
        print(f"grade:{self.grade()}")
        print(f"highest marks:{self.highest_marks()}")
        print(f"final result:{self.pass_or_fail()}")

    
name=input("enter the name:")
sub=int(input("enter number of subject:"))
mark_list=[]
for i in range(sub):
    marks=int(input(f"enter marks of sub{i+1}:"))
    mark_list.append(marks)


s1=student(name,mark_list)

s1.result()
