class BankAccount:
    
    # Constructor
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance

    # Method to deposit money
    def deposit(self, amount):
        self.balance += amount
        print("Amount Deposited:", amount)

    # Method to withdraw money
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Amount Withdrawn:", amount)
        else:
            print("Insufficient Balance!")

    # Method to check balance
    def check_balance(self):
        print("Current Balance:", self.balance)


# Creating an object
acc1 = BankAccount(123456, 1000)

# Using methods
acc1.deposit(500)
acc1.withdraw(300)
acc1.check_balance()