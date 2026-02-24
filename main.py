from service.banksystem import BankSystem


def main():
    bank = BankSystem()
    bank.load()

    def create_account(bank):
        name = input("Enter name of account owner: ")

        account = bank.create_account(name)
        print("Account Created Successfully")
        print(f"Account Number {account.account_number}")

    def find_account(bank):
        try:
            account_number = int(
                input("Enter account number of account you want to find: "))
        except ValueError:
            print("Invalid, account number not connected to an account: ")
            return

        account = bank.find_account(account_number)

        if not account:
            print("Account not Found")
            return

        print(account)

    def deposit(bank):
        try:
            account_number = int(
                input("Enter account number of account you want to deposit:"))
            amount = float(input("Enter amount you want to deposit: "))
        except ValueError:
            print("Invalid Input")
            return

        message = bank.deposit(account_number, amount)
        print(message)

    def withdraw(bank):
        try:
            account_number = int(
                input("Enter account number of account you want to withdraw: "))
            amount = float(input("Enter amount you want to withdraw: "))
        except ValueError:
            print("Invalid Input")
            return

        message = bank.withdraw(account_number, amount)
        print(message)


    def transfer(bank):
        try:
            source = int(input("Enter account_number of the sending account: "))
            target = int(input("Enter account_number of the receiving account: "))
            amount = float(input("Enter amount to transfer: "))
        except ValueError:
            print("Invalid Input")
            return
        message = bank.transfer(source, target,amount)
        print(message)
    
    def summary(bank):
        try:
            account_number = int(input("Enter account number: "))
        except ValueError:
            print("Invalid Input")
            return
        message = bank.summary(account_number)
        print(message)
    

    while True:
        print("BANK MENU")
        print("1.Create Account")
        print("2.Find Account")
        print("3.Deposit")
        print("4.Withdraw")
        print("5.Transfer Funds")
        print("6.Account Summary")
        print("7.Exit")

        try:
            choice = int(input("Choose a action (1-7): "))
        except ValueError:
            print("Invalid Choice!")
            continue

        if choice == 1:
            create_account(bank)

        elif choice == 2:
            find_account(bank)

        elif choice == 3:
            deposit(bank)

        elif choice == 4:
            withdraw(bank)

        elif choice == 5:
            transfer(bank)

        elif choice == 6:
            summary(bank)

        elif choice == 7:
            break

if __name__ == "__main__":
    main()