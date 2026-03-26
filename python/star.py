def pattern(a):
    for item in range(a):
        b=""
        for j in range(item+1):
            b=b+"*"
        print(b)
    return

pattern(4)