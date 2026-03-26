#string--method----

# x=1221
# x=str(x)

# rev=x[::-1]
# if x==rev:
#     print("pallindrome")
# else:
#     print("not a pallindrome")


#num pallindrome
''' x=1221
temp=x
sum=0
while x>0:
    r=x%10
    sum=(sum*10)+r
    x=x//10

if temp==sum:
    print("pallindrome")
else:
    print("not a pallindrome")'''

#using class and object
class Solution:
    def isPalindrome(self, x: int) -> bool:
        temp=x
        sum=0
        while x>0:
            r=x%10
            sum=(sum*10)+r
            x=x//10

        if temp==sum:
            return True
        else:
            return False
        
num=Solution()
res=num.isPalindrome(1001)
print(res)
    