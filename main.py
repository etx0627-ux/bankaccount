class BankAccount:
    def __init__(self, account_number,balance,name, company, nric):
        self.id=account_number
        self.balance=balance    
        self.name=name
        self.company=company
        self.nric=nric
        print("init is called")

    def balance(self):
        return self._balance
    
    def balance(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError("Balance must be numeric")
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = value

    def withdraw(self,amount):
        if self.balance<amount:
            print("Not enough balance")
        else:
            self.balance-=amount
            print(f"you withdrawn {amount}.account balance is {self.balance}")
    def deposit(self,amount):
        self.balance+=amount
        print(f"you deposit {amount}.account balance is {self.balance}")

    def transferred(self, amount, payeeaccount):
        if amount < self.balance:
            self.balance -= amount
            payeeaccount.balance += amount
            print(f"Sucessfully transferrd {amount} to {payeeaccount.name}. Account balanceis {self.balance}")
        
        else:
            print("No money")
  
my_account = BankAccount(account_number="676767",balance=300,name="dez", company="bala" ,nric="nric")
urmom_account=BankAccount(account_number="9877",balance=-9999,name="ur mom", company="bala", nric="nric")
my_account.transferred(-301, urmom_account)
print(my_account.balance)

