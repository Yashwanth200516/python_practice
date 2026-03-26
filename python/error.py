print("welcome to grade calculator")
try:
    marks=int(input("enter your marks:"))
    if marks>100 or marks<0:
        raise ValueError("marks should be within (0-100)")
except ValueError as e:
    print(f"error:{e}")
else:
    if marks>90:
        print("A grade")
    elif marks>80:
        print("B grade")
    elif marks>70:
        print("C grade")
    elif marks>60:
        print("D grade")
    else:
        print("fail")
finally:
    print("thank you for using ")