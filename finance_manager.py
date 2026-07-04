from transaction import Transaction
class FinanceManager:
    def __init__(self):
        self.transactions = []
        try:
            self.load_from_file()
        except FileNotFoundError:
            print("No existing transaction file found. Starting fresh.")          
    def add_transaction(self, transaction):
        self.transactions.append(transaction)
        self.save_to_file()
    def show_transactions(self):
        if len(self.transactions) == 0:
            print("No transactions found.")
        else:
            for t in self.transactions:
                t.display()
                print("------------------")
    def save_to_file(self, filename="transactions.txt"):
        with open(filename, "w") as file:
            for t in self.transactions:
                line = f"{t.category},{t.description},{t.amount}\n"
                file.write(line)
    def load_from_file(self, filename="transactions.txt"):
        self.transactions = []
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()
                category, description, amount = line.split(",")
                t = Transaction(category, description, float(amount))
                self.transactions.append(t)
    def delete_transaction(self, index):
        if index < 0 or index >= len(self.transactions):
            print("Invalid transaction number.")
        else:
            removed = self.transactions.pop(index)
            print(f"Removed: {removed.category}, {removed.description}, {removed.amount}")
            self.save_to_file()
    def delete_transaction1(self, index):
        if index < 0 or index >= len(self.transactions):
            print("Invalid transaction number.")
        else:
            removed = self.transactions.pop(index)
            print(f"Removed: {removed.category}, {removed.description}, {removed.amount}")
            self.save_to_file()

