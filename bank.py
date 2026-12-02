class Bank:
    def __init__ (self,accno,name,acctype,balance):
        self.accno=accno
        self.name=name
        self.acctype=acctype
        self.balance=balance
    def deposit(self,amount):
        self.balance=self.balance+amount
        print("Amount deposited:",amount)
    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance=self.balance-amount
            print("Amount withdrawn:",amount)
        else:
            print("Insufficient balance")
    def display(self):
        print("Account number:",self.accno)
        print("Name:",self.name)
        print("Account Type:",self.acctype)
        print("Balance:",self.balance)
b=Bank(101,"Anu","Savings",500)
b.display()
b.deposit(2000)
b.withdraw(1000)
print("Final Balance:",b.balance)



    
