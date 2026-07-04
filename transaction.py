class Transaction:
    def __init__(self,category,description,amount):
        self.category=category
        self.description=description
        self.amount=amount
    def display(self):
        print("Category:", self.category)
        print("Description:", self.description)
        print("Amount:", self.amount)
        

