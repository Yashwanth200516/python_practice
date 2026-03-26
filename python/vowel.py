value=input("enter a string value:").lower()
count=0
vowels="a","e","i","o","u"
for i in value:
    if i in vowels:
        count=count+1

print(count)