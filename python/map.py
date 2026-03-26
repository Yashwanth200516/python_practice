def even(a):
    if a%2==0:
        return a

num=[1,2,3,4,5,6,7,8,9]
even_num=list(filter(even,num))
print(f"num are:{even_num}")


