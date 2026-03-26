arr=[]
num=int(input("num of ele:"))

for i in range(1,num+1):
    ele=int(input(f"ele {i}:"))
    arr.append(ele)

largest=arr[0]
sec_largest=-9**10

for i in range(len(arr)):
    if arr[i]>largest:
        sec_largest=largest
        largest=arr[i]
    elif arr[i]<largest and arr[i]>sec_largest:
        sec_largest=arr[i]

print(f"largest num :{largest}")
print(f"second largest:{sec_largest}")