expenses=[2000,3000,1000,1500,2500]
sum=0
# for item in expenses:
#     sum=sum+item
# print(sum)

for i in range(len(expenses)):
    print("month:",(i+1),"\texpense:",expenses[i])
    sum=sum+expenses[i]
print("total expenses of all month:",sum)
