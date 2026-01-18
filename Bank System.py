#Base Class
class Account:
    def __init__(self, acc_num, owner, balance):
        self.__acc_num = acc_num  # "__" = Private & can't abale to access it from out of this class.
        self._owner = owner # Private but child class can access it.
        self.balance = balance # Public

    def get_acc_num(self):
        return self.__acc_num
    
    def deposit(self, amount):
        self.balance += amount
        print(f"{amount} deposited to {self.__acc_num}. New Balance: {self.balance} tk.")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{amount} withdrawn. New Balance: {self. balance} tk.")

#Sub Class / Inheritance
class Saving_acc(Account):
    def __init__(self, acc_num, owner, balance, interest_rate= 0.05):
        super().__init__(acc_num, owner, balance)
        self.interest_rate = interest_rate

    def withdraw(self, amount):
        if self.balance - amount < 100:
            print("Can't able to withdraw, minimum balance must be 100 tk.")
        else:
            super().withdraw(amount)

    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.deposit(interest)
        print(f"Interest added: {interest}\n")

#Inheritance + Polymorphism
class Current_acc(Account):
    def __init__(self, acc_num, owner, balance, OD_limit = 500): #OD = Over Draft or Negative Balance
        super().__init__(acc_num, owner, balance)
        self.OD_limit = OD_limit

    def withdraw(self, amount):
        if self.balance + self.OD_limit >= amount:
            self.balance -= amount
            print(f"{amount} withdrawn. New Balance: {self. balance} tk.")
        else:
            print("Overdraft limit exceeded!")

#Polymorphisom
def SAD(account): # SAD =  show_account_details
    print(f"Account: {account.get_acc_num()}\nOwner: {account._owner}\nBalance: {account.balance}\n")


#Object
if __name__ == "__main__":
    acc1 = Saving_acc(1023456789, "Alice Rahman", 1500.75)
    acc2 = Current_acc(2034567890, "Bob Karim", 2450.50)

    acc1.deposit(500), acc1.withdraw(346), acc1.add_interest()
    acc2.deposit(9433), acc2.withdraw(7363), acc2.deposit(6547)

    print(f"\nAccount Details:")
    for acc in acc1, acc2:
        SAD(acc)

#END