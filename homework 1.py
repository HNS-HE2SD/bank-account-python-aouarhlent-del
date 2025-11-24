# ======= CLIENT CLASS =======
class Client:
    def __init__(self, cin, firstName, lastName, tel=""):
        self.__CIN = cin
        self.__firstName = firstName
        self.__lastName = lastName
        self.__tel = tel
        self.__accounts = []

    # Getters
    def get_CIN(self): return self.__CIN
    def get_firstName(self): return self.__firstName
    def get_lastName(self): return self.__lastName
    def get_tel(self): return self.__tel

    # Setter
    def set_tel(self, tel): self.__tel = tel

    # Account management
    def add_account(self, account):
        self.__accounts.append(account)

    def list_accounts(self):
        print(f"\nAccounts of {self.__firstName} {self.__lastName}:")
        for acc in self.__accounts:
            print(f"  - Account {acc.get_code()} : {acc.get_balance()} DA")

    # Display client info
    def display(self):
        print(f"\nClient Info:\nCIN: {self.__CIN}\nName: {self.__firstName} {self.__lastName}\nTel: {self.__tel}")


# ======= ACCOUNT CLASS =======
class Account:
    __nbAccounts = 0

    def __init__(self, owner):
        Account.__nbAccounts += 1
        self.__code = Account.__nbAccounts
        self.__balance = 0.0
        self.__owner = owner
        self.__history = []

        # Link account to owner
        owner.add_account(self)

    # Getters
    def get_code(self): return self.__code
    def get_balance(self): return self.__balance
    def get_owner(self): return self.__owner
    def get_history(self): return self.__history

    # Add transaction history
    def add_history(self, text):
        self.__history.append(text)

    # Credit
    def credit(self, amount, from_account=None):
        if amount <= 0:
            print("Invalid credit amount.")
            return
        self.__balance += amount
        if from_account:
            self.add_history(f"Received {amount} DA from {from_account.get_owner().get_firstName()} {from_account.get_owner().get_lastName()} (Account {from_account.get_code()})")
        else:
            self.add_history(f"Credited +{amount} DA")

    # Debit
    def debit(self, amount, to_account=None):
        if amount <= 0:
            print("Invalid debit amount.")
            return
        if self.__balance < amount:
            print("Insufficient balance.")
            self.add_history(f"Failed debit of {amount} DA (insufficient balance)")
            return
        self.__balance -= amount
        self.add_history(f"Debited -{amount} DA")
        if to_account:
            to_account.credit(amount, self)
            self.add_history(f"Transferred {amount} DA to {to_account.get_owner().get_firstName()} {to_account.get_owner().get_lastName()} (Account {to_account.get_code()})")

    # Display account info
    def display(self):
        print(f"\nAccount Info:\nCode: {self.__code}\nOwner: {self.__owner.get_firstName()} {self.__owner.get_lastName()}\nBalance: {self.__balance} DA")

    @staticmethod
    def displayNbAccounts():
        print(f"\nTotal accounts created: {Account.__nbAccounts}")


# ======= TRANSACTION SUBCLASS =======
class Transaction(Account):
    def __init__(self, owner):
        super().__init__(owner)

    def displayTransactions(self):
        print(f"\nTransaction History for Account {self.get_code()} ({self.get_owner().get_firstName()} {self.get_owner().get_lastName()}):")
        if not self.get_history():
            print("  No transactions yet.")
        for h in self.get_history():
            print(f"  - {h}")


# ======= MAIN =======
C1 = Client(123, "Ali", "Benali", "0550123456")
C2 = Client(456, "Sara", "Lounis", "0770789654")

# Use Transaction subclass to track history
A1 = Transaction(C1)
A2 = Transaction(C2)

# Display clients and accounts
C1.display()
C2.display()
A1.display()
A2.display()

# Perform some transactions
A1.credit(10000)
A2.credit(5000)
A1.debit(3000)
A2.debit(6000)        # Should fail
A1.debit(2000, A2)    # Transfer from A1 to A2

# Display updated info
A1.display()
A2.display()

# Display transaction history
A1.displayTransactions()
A2.displayTransactions()

# List all accounts per client
C1.list_accounts()
C2.list_accounts()

# Total accounts
Account.displayNbAccounts()
