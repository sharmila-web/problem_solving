class Bank:
    def __init__(self, principal, rate, year):
        
        self.principal = principal
        self.rate = rate
        self.year = year

    def simple_interest(self):
        
        si = (self.principal * self.rate * self.year) / 100
        print(si)

    def compound_interest(self):
        
        amount = self.principal * ((1 + self.rate / 100) ** self.year)
        ci = amount - self.principal
        print(ci)



my_bank = Bank(principal=10000, rate=5, year=3)


