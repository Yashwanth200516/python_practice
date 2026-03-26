# names=["suresh","arun","ramesh","sita"]
# # new_list=sorted(names)
# # print(new_list)

# names.sort()
# print(names)

# cap=["hello","world","python","java"]
# letters=list(map(len,cap))
# print(letters)

def square(a):
    return a**2

nums=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
sq=list(map(square,nums))
print(f"squares={sq}")

cube=list(map(lambda x:x**3,nums))
print(f"cubes={cube}")
