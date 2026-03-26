import random
choice=("r","p","s")
play=True
while play:
    user_choice=input("Rock,Paper,scissor?(r/p/s):").lower()
    if user_choice not in choice:
        print("invalid")
        continue
    
    com_choice=random.choice(choice)

    print(f"you choose {user_choice}")
    print(f"computer choose {com_choice}")

    if user_choice==com_choice:
        print("tie")
        continue
    elif user_choice=="r" and com_choice=="s" or user_choice=="p" and com_choice=="r" or user_choice=="s" and com_choice=="p":
        print("you won")
    else:
        print("computer won")

    wish=input("wanna continue the game (y/n):").lower()

    
    if wish=="y":
        continue  
    elif wish=="n":
        print('thank you')
        break
    else:
        print('invalid choice')
        break
