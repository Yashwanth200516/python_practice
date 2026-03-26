#----two sum problem----
class Solution:
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i]+nums[j]==target:
                    return i,j

s1=Solution()
print(s1.twoSum([2,5,5,11],10))


#two pointers 
#two sum problems on sorted array
arr=[2,3,4,7,8,9,12]
target=19
left=0
right=len(arr)-1
while left<right:
    sum=arr[left]+arr[right]
    if sum==target:
        print("target found",arr[left],arr[right])
        break
    elif sum>target:
        right-=1
    elif sum<target:
        left+=1
if sum!=target:
    print("not found")





# arr1=[2,3,4,5]
# arr2=[6,7,8,9]
# target=11
# for i in range(len(arr1)):
#     for j in range(len(arr2)):
#         if arr1[i]+arr2[j]==target:
#             print(arr1[i],arr2[j])
