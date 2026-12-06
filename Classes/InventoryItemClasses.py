#BankAccount that raises a ValueError if you withdraw more than the balance.
#Bank account has money stored,
#Bank account prompts user to withdraw money
#If money withdrawn > balance, raise a value error.
#If not, print remaining money.

class BankAccount:
    def __init__(self, name, balance=0):
        self.Balance = balance
        self.Name = name

    def removeMoney(self, amount):
        if amount > self.Balance:
            raise ValueError("The amount you tried to withdraw is greater than what is currently there")
        else:
            self.Balance -= amount


    def AddMoney(self, amount):
        self.Balance -= amount

def main():
    Name = input("Name: ")
    InitialBalance = int(input("Initial balance: "))
   
    DudesBankAccount = BankAccount(Name, InitialBalance)

    print(f"Current balance: {DudesBankAccount.Balance}")

    while True:
        try:
            Option = int(input("Withdraw (1) or add (2) money?: "))
            if Option != 1 and Option != 2: 
                raise ValueError
            break
        except ValueError:
            print("Choose 1 or 2")


    if Option == 1:
        withdrawal = int(input("How much to withdraw?: "))
        DudesBankAccount.removeMoney(withdrawal)
        print(DudesBankAccount.Balance)
    elif Option == 2:
        Add = int(input("How much to deposit?: "))
        DudesBankAccount.AddMoney(Add)
        print(DudesBankAccount.Balance)
        
main()