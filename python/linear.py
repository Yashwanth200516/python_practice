num=int(input("enter the num of  elements:"))
new_list=[]

for i in range(num):
    arr=int(input(f"enter the array element {i+1}:"))
    new_list.append(arr)

print(new_list)
key=int(input("Enter the element to be search:"))
found=0

for item in range(num):
     if(key==new_list[item]):
         print("element found at poition",item+1)
         found=1
         break

if(found==0):        
    print("element not found in array")
