def factorial(num=4)->int:      #num=4 default argumment, if no arguments were return it will print default 
    factorial=1
    for i in range(1,num+1):
         factorial=factorial*i
    print("factorial is:",factorial)


# factorial(5)
# factorial(7)
# factorial(10)
factorial()