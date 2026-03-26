# num=int(input("enter number of students:"))

# students={}

# for i in range(num):
#     student=input("enter student name:")
#     mark=int(input("enter student marks:"))
#     students[student]=mark


# with open("student.txt","w+") as file:
#     for key,value in students.items():
#        file.write(f"{key}-{value}\n")
    

with open("student.txt","r") as file:
    
    for line in file:
        print(line.strip())