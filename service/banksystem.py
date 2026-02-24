from models.account import Account
from models.transaction import Transaction
import json
import os
class BankSystem:
    def __init__(self):
        self.accounts = {}
        self.transactions = []
        self.next_account_number = 1
        self.next_transaction_id = 1

    def create_account(self, owner_name):
        account = Account(self.next_account_number, owner_name,)
        self.accounts[account.account_number] = account
        self.next_account_number += 1

        self.save()
        return account

    def find_account(self, account_number):
        account = self.accounts.get(account_number)
        if account:
            return True, "Account Found!"
        else:
            return False, "Account not Found!"

    def deposit(self, account_number, amount):
        account = self.accounts.get(account_number)

        if account is None:
            return ("Account Not Found")
        success, message = account.deposit(amount)

        if success:

            transaction = Transaction(
                self.next_transaction_id,
                "deposit",
                amount,
                account
            )
            self.next_transaction_id += 1
            self.transactions.append(transaction)
        self.save()
        return message

    def withdraw(self, account_number, amount):
        account = self.accounts.get(account_number)
        if account is None:
            return ("Account not Found")
        success, message = account.withdraw(amount)
        if success:
            account.balance -= amount
            transaction = (
                self.next_transaction_id,
                "deposit",
                amount,
                account
            )
            self.next_transaction_id += 1
            self.transactions.append(transaction)
        self.save()
        return message

    def transfer(self, source_account, target_account, amount):
        source = self.accounts.get(source_account.account_number)
        target = self.accounts.get(target_account.account_number)

        if not source or not target:
            return "Invalid Account"
        if source.account_number == target.account_number:
            return "Cannot transfer to same account"

        success, message = source.withdraw(amount)
        if not success:
            return message

        target.deposit(amount)

        transaction = (
            self.next_transaction_id,
            "Transfer",
            amount,
            source,
            target
        )
        self.next_transaction_id += 1
        source.transactions.append(transaction)
        target.transactions.append(transaction)

        self.save()

        print("Transfer Successfull")

    def summary(self, account_number):
        account = self.accounts.get(account_number)

        if account is None:
            print("Account not found!")
            return

        print("ACCOUNT DETAILS")
        print(f"Account Number: {account.account_number}")
        print(f'Owner: {account.owner_name}')
        print(f'Balance: {account.account_balance}')
        print(f'\nTransaction History')

        if not account.transactions:
            print("No transaction yet")
            return

        for transaction in account.transactions:
            print(transaction)
        self.save()
    
    def save(self):
        data = []

        for account in self.accounts.values():
            account_data = {
                "Account Number": account.account_number,
                "Owner": account.owner_name,
                "Balance": account.balance
            }
            data.append(account_data)
        
        with open("bank_data.json","w") as file:
            json.dump(data, file, indent= 4)
    
    def load(self):

        try:
            with open("bank_data.json", "r")as file:
                data = json.load(file)
            
            for account_data in data:
                new_account= Account(
                    account_data["Owner"],
                    account_data["Account Number"]
                )
                new_account.balance = account_data["Balance"]

                self.accounts[new_account.account_number] = new_account
        except FileNotFoundError:
            pass
    
