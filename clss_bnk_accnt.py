class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance

    #credit method
    def deposit(self,damount):
        if damount<=0:
            print("Invalid Deposit Amount")
        else:
            self.balance+=damount
            print(f"Amount {damount} added sucessfully")

    #debit method
    def withdraw(self,wamount):
        if wamount<=0:
            print("Invalid Withdrawal")
        elif wamount>self.balance:
            print("Insufficient funds")
        else:
            self.balance-=wamount
            print(f"Amount {wamount} withdrawn successfully")
    
    #balance show
    def display_balance(self):
        print(f"Your balance is: {self.balance}")

    #transfer to other account
    def transfer(self, other_account, amount):
        if amount<=0:
            print("Invalid amount transfer")
        elif amount > self.balance:
            print("Insufficient Fund to transfer")
        else:
            self.balance-=amount
            other_account.balance+=amount
            print(f"Transfer of Rs. {amount} successful to account {other_account.name}")

        






acc1 = BankAccount("Aman" , 1000)
acc2= BankAccount("Rahul", 500)

acc1.deposit(500)
acc1.withdraw(300)
acc1.transfer(acc2, 400)

acc1.display_balance()
acc2.display_balance()