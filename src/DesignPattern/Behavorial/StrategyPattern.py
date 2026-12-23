from abc import ABC , abstractmethod


class PaymentStrategy(ABC):

    @abstractmethod
    def pay(amount : int):
        print("abstract print class")


class UPIpayment(PaymentStrategy):
    def pay(amount:int):
        print(f"Doing UPI payment of {amount}")

class PayPalpayment(PaymentStrategy):
    def pay(amount:int):
        print(f"Doing PayPal payment of {amount}")

class Cashpayment(PaymentStrategy):
    def pay(amount:int):
        print(f"Doing Cash payment of {amount}")

class contextClass():
    def __init__(self,strategy : PaymentStrategy):
        self.strategy = strategy

    def setStrategy(self,strategy : PaymentStrategy):
        self.strategy = strategy

    def processPayment(self, amount ):
        if amount < 0 :
            raise ValueError("Amount cannot be negative")

        self.strategy.pay(amount)

if __name__== "__main__" :
    pay = contextClass(UPIpayment)
    pay.processPayment(1000)
    pay.setStrategy(Cashpayment)
    pay.processPayment(500)
