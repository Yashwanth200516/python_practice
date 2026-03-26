import random

while True:
    choice=input("roll the dice?(y/n):").lower()
    if choice=='y':
        dice=random.randint(1,6)
        print(f"{dice}")
    elif choice=='n':
        print("thank you")
        break
    else:
        print("error")
        break