print("welcome to my bank management system\n")

class Bank_account:
    def __init__(self, account_holder_name, account_number, CNIC_number, phone_number,
                 account_type, account_balance , password):
        
        self.account_holder_name = account_holder_name
        self.account_number = account_number
        self.CNIC_number = CNIC_number
        self.phone_number = phone_number
        self.account_type = account_type
        self.account_balance = account_balance
        self.password = password

    def account_display_detail(self):
        print("customer name:", self.account_holder_name)
        print("account number:", self.account_number)
        print("CNIC number:", self.CNIC_number)
        print("phone number:", self.phone_number)
        print("account type:", self.account_type)
        print("account balance:", self.account_balance)

    def deposit(self, amount):
        if amount > 0:
            self.account_balance += amount
            print(f"Your amount {amount} is added. Current balance: {self.account_balance}")
        else:
            print("Invalid amount. Please enter a number greater than zero.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount. Please enter a number greater than zero.")
        elif amount > self.account_balance:
            print(f"Insufficient balance! Available balance is: {self.account_balance}")
        else:
            self.account_balance -= amount
            print(f"Withdrew {amount}. Remaining balance: {self.account_balance}")


input1 = input("What is your name: ").strip()
input2 = input("Enter your account number: ").strip()

while True:
    input3 = input("Enter your CNIC number: ").strip()
    if len(input3) == 13 and input3.isdigit():
        print("Your CNIC is added")
        break
    else:
        print("Invalid CNIC number")

while True:
    input4 = input("Enter your phone number: ").strip()
    if len(input4) == 11 and input4.isdigit():
        print("Your phone number is added")
        break
    else:
        print("Invalid phone number")

while True:
    input5 = input("Which account type do you want to create (savings / fixed / current): ").lower().strip()
    if input5 in ("savings", "fixed", "current"):
        print("Your account type is added")
        break
    else:
        print("Invalid type")

input6 = 0

while True:
    input7 = input("Set your 4 digits pin: ")
    if len(input7) == 4 and input7.isdigit():
        break 
    else:
        print("Invalid pin. please retry")

account1 = Bank_account(input1, input2, input3, input4, input5, input6 , input7)
transaction_history = []

while True:
    print("\n--- Bank Menu ---")
    print("1 - View Account Details")
    print("2 - Deposit Money")
    print("3 - Withdraw Money")
    print("4 - transaction history")
    print("5 - Exit")

    choice = input("Choose an option (1-4): ").strip()

    if choice == "1":
        print("\n__________Account details____________")
        account1.account_display_detail()
        
    elif choice == "2":

        try:
            deposit_amount = float(input("Enter amount to deposit: "))
            attempts = 0
            print("you have three attempts")
            for password1 in range(3):
                password1 = input("Enter your pin: ")
                if password1 == input7:
                    account1.deposit(deposit_amount)
                    transaction_history.append(("deposit amount:",deposit_amount))
                    break
                else:
                    print("please enter the valid pin.")
                    attempts += 1
                    if attempts == 3:
                        print("you reach the limit. And you cannot deposit money") 

        except ValueError:
            print("Invalid input! Please enter a valid number.")

    elif choice == "3":
        try:
            withdraw_amount = float(input("Enter amount to withdraw: "))
            attempts = 0
            print("you have three attempts")
            for password2 in range(3):
                password2 = input("Enter your pin: ")
                if password2 == input7:
                    account1.withdraw(withdraw_amount)
                    transaction_history.append(("withdraw amount:",withdraw_amount))
                    break
                else:
                    print("please enter the valid pin.")
                    attempts += 1
                    if attempts == 3:
                        print("you reach the limit. And you cannot withdraw money")

        except ValueError:
            print("Invalid input! Please enter a valid number.")\

    elif choice == "4":
        print(transaction_history)

    elif choice == "5":
        print("Thank you for using our bank management system!")
        break

    else:
        print("Invalid choice! Please select 1, 2, 3, or 4.")