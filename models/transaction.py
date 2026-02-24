class Transaction:
    def __init__(self,transaction_id,amount,source_account,t_type):
        self.transaction_id = transaction_id
        self.amount = amount
        self.type = t_type
        self.source_account = source_account

    def __str__(self):
        return F"Type: {self.type}\nAmount: {self.amount}\nSource: {self.source_account}\nTransaction ID: {self.transaction_id}"
    
       