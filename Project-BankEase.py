import datetime
import json


accounts={}

class BankAccount:
    def __init__(self, name, account_number, balance=0):
        self.name = name
        self.account_number = account_number
        self.balance = balance

def depositeAmount():
    file=open("accounts.json","r")
    accounts=json.load(file)
    acc_no=input("Enter account number: ")
    amount=float(input("Enter deposit amount: "))
    if acc_no not in accounts:
        print("Account number not found!")
        return
    if amount <= 0:
        print("Invalid deposit amount!")
        return
    accounts[acc_no]["Initial Deposit"] += amount
    file=open("accounts.json","w")
    json.dump(accounts,file,indent=4)
    print(f"₹{amount} deposited successfully.")

def withdrawAmount():
    file=open("accounts.json","r")
    accounts=json.load(file)
    acc_no=input("Enter account number: ")
    amount=float(input("Enter withdrawal amount: "))
    if acc_no not in accounts:
        print("Account number not found!")
        return
    if amount <= 0:
        print("Invalid withdrawal amount!")
        return
    if amount > accounts[acc_no]["Initial Deposit"]:
        print("Insufficient balance!")
        return
    accounts[acc_no]["Initial Deposit"] -= amount
    file=open("accounts.json","w")
    json.dump(accounts,file,indent=4)
    print(f"₹{amount} withdrawn successfully.")

def createaccount():
    name=input("Enter account holder name: ")
    account_number=datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    initial_deposit=float(input("Enter initial deposit amount: "))
    PAN=input("Enter PAN number: ")
    
    details={
        "account number": account_number,
        "Initial Deposit": initial_deposit,
        "PAN": PAN,
        "Account Holder": name, 
    }
    accounts[account_number]=details
    file=open("accounts.json","w")
    json.dump(accounts,file,indent=4)
        
    print("\nAccount created successfully!\n")
    
def checkbalance():
    file=open("accounts.json","r")
    accounts=json.load(file)
    acc_no=input("Enter account number: ")
    if acc_no not in accounts:
        print("Account number not found!")
        return
    balance=accounts[acc_no]["Initial Deposit"]
    print(f"Current Balance: ₹{balance}") 

def show_balance():
    file=open("accounts.json","r")
    accounts=json.load(file)
    acc_no=input("Enter account number: ")
    if acc_no not in accounts:
        print("Account number not found!")
        return
    details=accounts[acc_no]
    print("\nAccount Details:")
    for key, value in details.items():
        print(f"{key}: {value}")
    print()
 

print("\n_-_-_-_-Welcome to BankEase_-_-_-_-\n")
while True:
        print("1. Create account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Show Account Details")
        print("6. Exit")

        choice = input("Enter your choice: ")
        if choice == "1":
            createaccount()
            depositeAmount()
        elif choice == "2":
            depositeAmount()
        elif choice == "3":
            withdrawAmount()
        elif choice == "4":
            checkbalance()
        elif choice == "5":
            show_balance()
        elif choice == "6":
            print("Thank you for using BankEase. Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")

