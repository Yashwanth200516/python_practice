# arr = [3, 7, 1, 9, 4]
# sum=0
# for i in range(len(arr)):
#     sum+=arr[i]
    
# print(sum)

arr = [10, 40, 30, 20, 50]
min1=arr[0]
min2=10**99
for i in range(1,len(arr)):
    if arr[i]<min1:
        min2=min1
        min1=arr[i]
       
    elif arr[i]>min1 and arr[i]<min2:
        min2=arr[i]

print(min1)
print(min2)

