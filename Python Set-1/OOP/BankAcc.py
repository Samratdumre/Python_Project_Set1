class Account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account =acc

    def withdraw(self, amount):
        self.balance -= amount
        print("Rs", amount, "was Withdrawn" )
        print("Total balance=",self.check_balance())

    def deposit(self, amount):
        self.balance += amount
        print("Rs", amount, "was Deposited" )
        print("Total balance=",self.check_balance())

    def check_balance(self):
        return self.balance

acc1=Account(100000,11111)
acc1.deposit(10000)
acc1.withdraw(100)
acc1.check_balance()
 
