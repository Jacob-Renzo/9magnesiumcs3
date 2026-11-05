
class BankAccount:
    def __init__(self, account_number, balance):
        self.__account_number = account_number
        self.__balance = balance

    #setter for account number
    def set_account_number(self, number):
        self.__account_number = number

    #setter for balance
    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Warning: Balance cannot be negative!")

    #getter for account number
    def get_account_number(self):
        return self.__account_number

    #getter for balance
    def get_balance(self):
        return self.__balance


#creates an object
account = BankAccount("12345", 1000)

#displays account information
print("Account Number:", account.get_account_number())
print(f"Balance: ₱{account.get_balance():,.2f}")

#updates account information
account.set_account_number("67890")
account.set_balance(8000)

#displays updated information
print("\nUpdated Account:")
print("Account Number:", account.get_account_number())
print(f"Balance: ₱{account.get_balance():,.2f}")

#tries a negative balance
account.set_balance(-1000)
