class InsufficientFundsError(Exception): #all errors are classes. We made a custom error here. 
    pass

class BankAccount:
    NumOfBankAccounts = 0 #class variable
    
    OwnersAndTransactions = {} #a list of ppl with their deposits and their withdrawals.
    #"Owner" : {
        #   "Deposits", list of deposits
        #   "Withdrawals" list of withdrawals
      # }

    def __init__(self, owner, StartingBalance=0):
        self.Owner = owner
        self._balance = StartingBalance #the underscore here is the real variable. It can be changed. But it signifies theat it must not be changed.
        BankAccount.OwnersAndTransactions[owner] = {"Deposits": [], "Withdrawals": []}#currently empty. Add everytime a deposit is made

        BankAccount.NumOfBankAccounts += 1

    @property
    def balance(self): #what we use for getting that read-only varibale.
        return self._balance

    def Withdraw(self, amountToWithdraw):
        if amountToWithdraw > self._balance: 
            raise InsufficientFundsError(f"You tried to withdraw more money than you have in your bank account! {amountToWithdraw} > {self._balance}")

        if amountToWithdraw <= 0:
            raise ValueError("Withdrawal must be positive!")
        
        self._balance -= amountToWithdraw
        BankAccount.OwnersAndTransactions[self.Owner]["Withdrawals"].append(amountToWithdraw)
        print(self._balance)
    
    def Deposit(self, amountToDeposit):
        if amountToDeposit <=0:
            raise ValueError("Deposit must be positive!")
        self._balance += amountToDeposit
        BankAccount.OwnersAndTransactions[self.Owner]["Deposits"].append(amountToDeposit)
        print(self._balance)

    def __str__(self): #__str__ is a method that defines what an object looks like as text, so print(obj) and
        return f"{self.Owner}'s bank account balance is: ${self._balance}"

def main():
    Name = input("What is your name:")
    PlrsBankAccount = BankAccount(Name)
    while True:
        try:
            Inp = int(input("What is your input? 1 (withdraw), 2 (deposit), 3 (see bank details), 4 (see transaction history), 5 (exit)?"))
            
            if Inp == 1:
                withdraw = int(input("How much to withdraw?: "))
                PlrsBankAccount.Withdraw(withdraw)
            
            elif Inp == 2:
                deposit = int(input("How much to despoit?: "))
                PlrsBankAccount.Deposit(deposit)
            
            elif Inp == 3:
                print(PlrsBankAccount)
            
            elif Inp == 4:
                print(BankAccount.OwnersAndTransactions)
            
            elif Inp == 5:
                print("Leaving!")
                break
                
        except InsufficientFundsError as errorPrint:
            print(errorPrint)
        except ValueError:
            print("Please enter a valid number")
        else:
            print("Please choose from options 1-5")


main()