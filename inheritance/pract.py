class PaymentMethod:
    def __init__(self, amount):
        self.amount=amount
        

    def print_receipt(self):
        print("total bill amount is",self.amount)
        

class CashPayment(PaymentMethod):
    def __init__(self, amount, cash_given):
        super().__init__(amount)
        self.cash_given=cash_given
        

    def calculate_change(self):
        print("balance",self.cash_given-self.amount)

class CardPayment(PaymentMethod):

    def __init__(self, amount, card_number_last4):
        super().__init__(amount)
        self.card_number_last4=card_number_last4
        

    def swipe_card(self):
         Print ("card processing")
        

cash_order = CashPayment(amount=450, cash_given=500)
cash_order.print_receipt()
cash_order.calculate_change()