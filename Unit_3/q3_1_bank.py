# Name: Geet Vegad | Roll No: RU-25-10525 | Unit: 3 | Question: 3.1
# Banking application using classes

class BankAccount:
    total_accounts = 0           # class variable
    interest_rate = 4.0          # class variable

    def __init__(self, acc_no, name):
        self._acc_no = acc_no            # protected (ek underscore)
        self.name = name
        self.__balance = 0               # private (do underscore)
        self.history = []
        BankAccount.total_accounts += 1

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited " + str(amount))
            print("Deposit done")
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if amount > self.__balance:      # overdraft protection
            print("Not enough balance")
            return False
        self.__balance -= amount
        self.history.append("Withdrew " + str(amount))
        print("Withdraw done")
        return True

    def transfer(self, other, amount):
        if self.withdraw(amount):
            other.deposit(amount)
            self.history.append("Transferred " + str(amount) + " to " + other._acc_no)

    @classmethod
    def change_rate(cls, rate):          # class variable badalta hai
        cls.interest_rate = rate

    @staticmethod
    def valid_acc_no(acc_no):            # self ya cls nahi chahiye
        return acc_no.isdigit() and len(acc_no) == 6

accounts = {}

while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.History 6.Change rate 7.Show all 0.Exit")
    ch = input("Choice: ")
    if ch == "0":
        break
    elif ch == "1":
        no = input("6-digit account number: ")
        if BankAccount.valid_acc_no(no) and no not in accounts:
            accounts[no] = BankAccount(no, input("Name: "))
            print("Account created")
        else:
            print("Invalid or duplicate account number")
    elif ch in ["2", "3", "4", "5"]:
        no = input("Your account number: ")
        if no not in accounts:
            print("Account not found")
            continue
        acc = accounts[no]
        if ch == "5":
            print(acc.history)
        elif ch == "4":
            to = input("Send to account number: ")
            if to in accounts:
                acc.transfer(accounts[to], float(input("Amount: ")))
            else:
                print("Receiver not found")
        else:
            amt = float(input("Amount: "))
            if ch == "2":
                acc.deposit(amt)
            else:
                acc.withdraw(amt)
    elif ch == "6":
        BankAccount.change_rate(float(input("New rate: ")))
    elif ch == "7":
        print("Total accounts:", BankAccount.total_accounts, "| Rate:", BankAccount.interest_rate)
        for a in accounts.values():
            print(a._acc_no, a.name, a.get_balance())
    else:
        print("Invalid choice")
