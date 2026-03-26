'''Design a system to simulate a bank's operations, where users can create
 accounts, name and withdraw money, and check their account balance.

Extend functionality to include multiple account types 
(e.g., savings, current) with unique behaviors like interest 
calculation or overdraft limits.
Emphasize encapsulation, inheritance and polymorphism.'''

class bank:
    def __init__(self,name,city):
        self.name=name
        self.city=city

class account(bank):
    def __init__(self,acc_no,name,balance):
        super().__init__()
        self.acc_no=acc_no
        self.name=name
        self._balance=balance

    def deposit_money(self,amount):
        self._balance+=amount

    def withdraw_money(self,amount):
         self._balance -= amount
         return self._balance

class current(account):
    def __init__(self, acc_no, name, balance):
        super().__init__(acc_no, name, balance)

    def interest(self):
        

class saving(account):
    def __init__(self, acc_no, name, balance):
        super().__init__(acc_no, name, balance)




    