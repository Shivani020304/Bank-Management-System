import json          #javaScript Object Notation


def show_menu():
    print('''================================
      WELCOME TO ABC BANK
================================''')
 
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Transection History")
    print("6. Exit")

next_account_number =1001
accounts=[]

def save_accounts():
    with open("accounts.json", "w") as file:
        json.dump(accounts, file, indent=4)


def load_accounts():
    global accounts, next_account_number

    try:
        with open("accounts.json", "r") as file:
            accounts = json.load(file)

        if accounts:
            next_account_number = max(
                account["account_number"] for account in accounts
            ) + 1

    except FileNotFoundError:
        accounts = []

def get_integer_input(message):

    try:
        value = int(input(message))
        return value

    except ValueError:
        print("Invalid Input! Please enter a number.")
        return None

def get_positive_integer(message):
    value = get_integer_input(message)

    if value is None:
        return None

    if value <= 0:
        print("Please enter a positive number!")
        return None

    return value

def create_account():
    global next_account_number

    name = input("Enter your name: ").strip()
    if not name:
        print("Name cannot be empty!")
        return None
    
    amount = get_positive_integer("Enter Amount: ")
    if amount is None:
        return None

    print("1. Saving Account")
    print("2. Current Account")

    account_choice = get_integer_input("Select Account Type: ")
    
    if account_choice is None:
        return None

    if account_choice == 1:
        account_type = "Savings"
        print("Saving Account created !")

    elif account_choice == 2:
        account_type = "Current"
        print("Current Account created !")

    else:
        print("Invalid Account Type")
        return None
    
    account_number = next_account_number
    next_account_number += 1
        
    
    account = {
        "name" : name,
        "balance":amount,
        "account_number":account_number,
        "account_type" : account_type,
        "transections":[{         
            "type": "Initial Deposit",
            "amount": amount,
            "balance_after": amount
        }]
    } 
    
    print("Account Created Successfully!")
    print("Your Account Number:", account_number)
    return account

def deposit_money():
    
    account_number = get_positive_integer("Enter Account Number: ")
    if account_number is None:
        return
    
    deposit_amount = get_positive_integer("Enter deposit amount: ")
    if deposit_amount is None:
        return
        
    for account in accounts:
    
        if account_number == account["account_number"] :
    
            account["balance"] += deposit_amount
            print("Deposit Successful!")
            print("Updated Balance:",account["balance"])
            
            account["transections"].append({
                "type" :"Deposit",
                "amount":deposit_amount,
                "balance_after":account["balance"]
              
            })
            save_accounts()
            break
        
    
    else:
        print("Account Not Found !")
       


def withdraw_money():
    
    account_number = get_positive_integer("Enter Account Number: ")
    if account_number is None:
        return
    
    withdraw_amount = get_positive_integer("Enter withdraw amount: ")
    if withdraw_amount is None:
        return
          
    for account in accounts:

        if account_number == account["account_number"] :
    
            if withdraw_amount > account["balance"]:
                print("Insufficient Balance !")
                return
    
            account["balance"] -= withdraw_amount
            print(" withdraw Successful!")
            print("Updated Balance:",account["balance"])
            
            account["transections"].append({
            "type" :"Withdraw",
            "amount":withdraw_amount,
            "balance_after":account["balance"]
        })
            save_accounts()
            break

    else:
        print("Account Not Found !") 
        
def check_balance():
            
    
    account_number = get_positive_integer("Enter Account Number: ")
    if account_number is None:
        return
            
    for account in accounts:

        if account_number == account["account_number"] :
            print("Name:",account["name"])
            print("Account Type:", account["account_type"])
            print("Balance is :",account["balance"])
            break
    
    else:
        print("Account Not Found !")    


def transection_history ():
    
    account_number = get_positive_integer("Enter Account Number: ")
    if account_number is None:
            return
    
    for account in accounts:
        if account_number == account["account_number"]:
            
            for transection in account["transections"]:
                    print("Transection Type:", transection["type"])
                    print("Amount:", transection["amount"])
                    print("Balance After:", transection["balance_after"])
                    print("------------------------------")
            break
    else:
        print("Account Not Found !")


load_accounts()
  
while True:
    
    
    show_menu()
    
    choice = get_integer_input("Enter your Choice: ")
    if choice is None:
        continue

    if choice ==1:
        print("Your choice is 1...it means you want to Create an Account !")
        
        account1 = create_account()
        if account1 is not None:
            accounts.append(account1)
            save_accounts()

    elif choice ==2:
        print("Your choice is 2...it means you want to Deposit Money !")
        deposit_money()
            
    elif choice ==3:
        print("Your choice is 3...it means you want to Withdraw Money !")
        withdraw_money()
        
    elif choice ==4:
        print("Your choice is 4...it means you want to Check Balance !")
        check_balance()
        
    elif choice == 5:
        print("Your choice is 5...it means you want to Check Transection History!")  
        transection_history()
         
    elif choice == 6:
            print("Exit....Thankyou for using ABC Bank !")  
            break 
    else:
        print("Invalid Input...Please try again !")
    

# Account = {
#     "name":"Shivani",
#     "Account_no":1001,
#     "Balance":10000,
#     "Account Type":"Savings"    
# }

# print("Current Balance:",Account["Balance"])

# deposit_amount = int(input("Enter Deposit Amount: "))

# Account["Balance"] += deposit_amount
# print("Updated Balance:",Account["Balance"])



# Account = {
#     "name":"Shivani",
#     "Account_no":1001,
#     "Balance":10000,
#     "Account Type":"Savings"    
# }

# print("Current Balance:",Account["Balance"])

# withdraw_amount = int(input("Enter withdraw Amount: "))

# if withdraw_amount <=0:
#     print("Invalid Withdrawal Amount!")
# elif withdraw_amount <= Account["Balance"]:
#     Account["Balance"] -= withdraw_amount  
#     print("Withdrawal Successful!")
#     print("Updated Balance:",Account["Balance"])
# else:
#     print("Insufficient Balance !")







# account1 = create_account()
# if account1 is not None:
#     accounts.append(account1)
# print("========  All Bank Accounts  =========")

# for account in accounts:
#     print(account["name"])
#     print(account["account_number"])
#     print(account["balance"])


# account2 = create_account()
# if account2 is not None:
#     accounts.append(account2)
# print("========  All Bank Accounts  =========")

# for account in accounts:
#     print(account["name"])
#     print(account["account_number"])
#     print(account["balance"])