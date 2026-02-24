class Account:
    def __init__(self,account_number,owner_name,):
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = 0
        self.transcation= []

    def deposit(self,amount):
        if amount <= 0:
            return False, "Deposit must be positive"
        else:
            self.balance += amount
            return True, "Deposit Successfull"
        
    def withdraw(self,amount):
        if amount > self.balance:
            return False, "Error, Insuffiecient balance"
        if amount <= 0:
            return False, "Withdraw must be positive"
        
        self.balance -= amount
        return True, "Withdraw Successfull"
    def transcation(self,transaction):
        self.transcatio.append(transaction)
        return True, "Transaction Recorded"
    
    def __str__(self):
        return F"Account: {self.account_number},\nOwner: {self.owner_name}\nBalance: {self.balance}"
