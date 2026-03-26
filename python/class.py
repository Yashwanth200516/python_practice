class bank:
    def __init__(self,acc_num,balance,deposit,withdraw):
        self.__acc_num=acc_num
        self.__balance=balance
        self.deposit=deposit
        self.withdraw=withdraw

    def acc_number(self):
        print(self.__acc_num) 

    def check_balance(self):
        print(self.__balance)
        
    def deposit_money(self):
        print(self.deposit)

    def withdraw_money(self):
        print(self.withdraw)


bank1=bank(1234,5000,3000,0)

bank1.deposit_money()



       
   




