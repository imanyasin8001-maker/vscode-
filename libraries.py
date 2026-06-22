class bankbalance: 
    def __init__(self, name, balance):
        self.name = name
        self.balance =  balance
        
    def deposit(self, amount):
        self.balance += amount
        print(f"deposited : {amount}")
        
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"withdrawn : {amount}")
        else:
            print("Insufficient balance")
            
    def check_balance(self):
        print(f"Balance : {self.balance}")


account = bankbalance("Iman", 1000)

while True:
    print("1.Deposit")
    print("2.withdraw")
    print("3.Check Balance")
    print("4.Exit")

    choice = input("enter your Choice : ")

    if choice == "1":
        amount = int(input("Enter Amount: "))
        account.deposit(amount)

    elif choice == "2":
        amount = int(input("Enter Amount: "))
        account.withdraw(amount)

    elif choice == "3":
        account.check_balance()

    elif choice == "4":
        break
    
    else:
        print("Invalid choice")
        
        
    