class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount
    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
        else:
            print("Insufficient funds")
    def get_balance(self):
        return self.balance
# create bank account object
account = BankAccount("Alice", 1000)  
account.deposit(500)
account.withdraw(2000)  # This should print "Insufficient funds"
print(f"Account holder: {account.name}, Balance: {account.get_balance()}")  


account2 = BankAccount("Erick", 1500)
account2.withdraw(300)
print(f"Account holder: {account2.name}, Balance: {account2.get_balance()}")