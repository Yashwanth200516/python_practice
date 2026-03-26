import random
rand_num=random.randint(1,100)
attempt=0
max_attempt=10
try:
    while True:
        guess=int(input("guess the number:"))
        attempt+=1
        if attempt<=max_attempt:
            if guess==rand_num:
                print(f"congratulations...! ,you guessed the right number:{guess}")
                break
            elif rand_num>guess:
                 print("enter high value")
            else:
                 print("enter low value")
        else:
             print("game over....//")
             break
        
except Exception as e:
    print("enter numbers only")
    
finally:  
    print("total attempt=",attempt)