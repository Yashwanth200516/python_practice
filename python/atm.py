class bank:
    def __init__(self,balance):
        self.__balance=balance

    def deposit(self,amount):
        self.__balance=amount+self.__balance

    def withdraw(self,amount):
        if amount>self.__balance:
            print("insufficient funds")
        else:
            self.__balance-=amount

    def show_balance(self):
        print(self.__balance)



'''
def display():
    print("....canara bank....")
    print("1.check balance\n2.deposit\n3.withdraw\n4.exit")

balance=0
while True:
    display()
    choice=int(input("enter your choice:"))
    if choice==1:
        print(balance)
    elif choice==2:
        dep=int(input("enter money to deposit:"))
        balance+=dep
        print(f"total amount :{balance}")

    elif choice==3:
        withdraw=int(input("enter money to withdraw:"))
        if withdraw>balance:
            print("insufficient funds")
        else:
            balance-=withdraw
            print(f"withdraw success,balance:{balance}")
    elif choice==4:
        print("thank you")
        break
    else:
        print("enter valid choice")
'''


#hackerrank type

'''
class bank:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance

    def deposit(self,amount):
        self.balance+=amount

    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance-=amount
        else:
            print("insufficient funds")

    def check_balance(self):
        print(f"remaining balance:{self.balance}")

myname=input("name:")
bal=int(input("balance:"))
dep=int(input("deposit:"))
withdrew=int(input("withdraw:"))
b=bank(myname,bal)
b.deposit(dep)
b.withdraw(withdrew)

b.check_balance()

'''