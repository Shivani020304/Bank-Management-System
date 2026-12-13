import json

accounts = []

class BankAccount:
    def __init__(self,name,balance,account_number):
        self.name = name
        self.__balance = balance
        self.account_number = account_number
        # print(self.name,self.balance,self.account_number)
      
    def deposit(self,amount):
        if amount > 0:
            self.__balance = self.__balance +amount
            print("Amount deposited successfully!")
            print("Updated balance is:",self.__balance)
            save_accounts()
        else:
            print("Invalid Amount!")
        
    def withdrawn(self,amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance = self.__balance - amount
            print("Amount withdrawn successfully!")
            print("Updated balance is:",self.__balance)
            save_accounts()
        else:
            print("Insufficient balance!")
    
    def get_balance(self):
        return self.__balance
    
    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
            print("Balance updated successfully!")
        else:
            print("Invalid balance!")
    
        
    def show_balance(self):
        print("Your balance is :",self.__balance)
        
    def show_details(self):
        print("Account Holder name :",self.name)
        print("Account Number :",self.account_number)
        print("Current balance :",self.__balance)
        

class SavingsAccount(BankAccount):
    
    def withdrawn(self, amount):
        if amount > 0 and amount <= self.get_balance():
            self.set_balance(self.get_balance() - amount)
            print("Savings Account: Withdrawal successful!")
            save_accounts()
        else:
            print("Insufficient balance in your account!")



class CurrentAccount(BankAccount):
    pass
       
def save_accounts():
    data = []

    for account in accounts:
        data.append({
            "name": account.name,
            "balance": account.get_balance(),
            "account_number": account.account_number,
            "account_type": type(account).__name__.replace("Account", "")
        })

    with open("accounts.json", "w") as file:
        json.dump(data, file, indent=4)

    print("Accounts saved successfully!")
    

def load_accounts():
    global accounts

    try:
        with open("accounts.json", "r") as file:
            data = json.load(file)

        for item in data:
            if item["account_type"] == "Savings":
                account = SavingsAccount(
                    item["name"],
                    item["balance"],
                    item["account_number"]
                )
            else:
                account = CurrentAccount(
                    item["name"],
                    item["balance"],
                    item["account_number"]
                )

            accounts.append(account)

        print("Accounts loaded successfully!")

    except FileNotFoundError:
        print("No previous account data found !")




def create_account():
    try:
        name = input("Enter Account Holder name: ")
        balance = float(input("Enter initial balance: "))
        account_number = int(input("Enter account number: "))

        if balance <= 0:
            print("Initial balance must be positive!")
            return

        if find_account(account_number):
            print("Account number already exists!")
            return

        print("\nSelect Account Type:")
        print("1. Savings Account")
        print("2. Current Account")

        choice = input("Enter your choice: ")

        if choice == "1":
            account = SavingsAccount(name, balance, account_number)

        elif choice == "2":
            account = CurrentAccount(name, balance, account_number)

        else:
            print("Invalid choice!")
            return

        accounts.append(account)
        print("Account created successfully!")
        save_accounts()

    except ValueError:
        print("Invalid input! Please enter correct values.")

    
    
def find_account(account_number):
    for account in accounts:
        if account.account_number == account_number:
            return account
    return None


def main_menu():
    while True:
        print("\n===== BANK MANAGEMENT SYSTEM =====")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. Show Account Details")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            create_account()

        elif choice == "2":
            try:
                acc_no = int(input("Enter account number: "))
                amount = float(input("Enter deposit amount: "))

                account = find_account(acc_no)

                if account:
                    account.deposit(amount)
                else:
                    print("Account not found!")

            except ValueError:
                print("Please enter numbers only!")

        elif choice == "3":
            try:
                acc_no = int(input("Enter account number: "))
                amount = float(input("Enter withdrawal amount: "))

                account = find_account(acc_no)

                if account:
                    account.withdrawn(amount)
                else:
                    print("Account not found!")

            except ValueError:
                print("Please enter numbers only!")

        elif choice == "4":
            acc_no = int(input("Enter account number: "))
            account = find_account(acc_no)

            if account:
                account.show_balance()
            else:
                print("Account not found!")

        elif choice == "5":
            acc_no = int(input("Enter account number: "))
            account = find_account(acc_no)

            if account:
                account.show_details()
            else:
                print("Account not found!")

        elif choice == "6":
            print("Thank you for using our bank!")
            break

        else:
            print("Invalid choice!")



load_accounts()
main_menu()

