class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount Deposited successfully")
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print("Amount withdrawn successfully")
        else:
            print("Insufficient balance or invalid amount")


b1 = BankAccount(5000)
print("Current balance:", b1.balance)

b1.deposit(int(input("Enter the Amount to deposit:")))
print("Balance After Deposit:", b1.balance)

b1.withdraw(int(input("Enter the Amount to Withdraw:")))
print("Balance After Withdrawal:", b1.balance)
