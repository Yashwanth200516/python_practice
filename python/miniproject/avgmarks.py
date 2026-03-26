def grade(marks):
    if marks>90:
        return "A"
    elif marks>80:
        return "B"
    elif marks>65:
        return "C"
    elif marks>=50:
        return "D"
    else:
        return "F"

sum=0   

try:
    sub=int(input("enter num of subjects:"))
    if sub>1 and sub<=6:
        for i in range(sub):
            mark=int(input(f"enter mark in subject {i+1} (0-100):"))
            sum=sum+mark
            if mark>100 or mark<0:
                # print("please enter a marks between(0-100)")
                raise ValueError("enter a valid marks between (0-100)")
    else:
        print("please enter valid num of subjects")
    if sum>0:    
        avg=sum/sub
        print(f"Total marks is:{sum}")
        print("Your grade is:",grade(avg))   
except ValueError as e:
    print(e)