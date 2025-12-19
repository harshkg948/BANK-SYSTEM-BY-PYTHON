class Bank:
    def __init__(self,name,acc_no,balance,amount=0):
        self.name = name
        self.acc_no = acc_no
        self.balance = balance
        self.amount = amount
    def display(self):
        print(f"hello {self.name} welcome to our bank your acc_no is {self.acc_no} and your total balance is {self.balance} ")
    def credit(self,amount):
        self.balance += amount
        print(f"amount {amount} successfully creditted to your account total balance now is {self.balance}")
    def debit(self,amount):
        if self.balance < amount:
            print(f"you don't have limited balance to debit {amount}")
            print(f"current balance: {self.balance}")
        else:
            self.balance -= amount
            print(f"rupees {amount} debitted from your account ")
            print(f"current balance : {self.balance}")
c1 = Bank("harsh",1234,40000)
c1.display()
c1.credit(45000)
c1.debit(10000)
c1.debit(90000)                    

                      
