# Реализация паттерна Factory Method
from abc import ABC, abstractmethod
# Интерфейс 
class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass
# продукт 1
class CardPayment(Payment):
    def pay(self, amount):
        print(f"Оплата банковской картой: {amount} руб.")

# продукт 2
class WalletPayment(Payment):
    def pay(self, amount):
        print(f"Оплата электронным кошельком: {amount} руб.")

# Абстрактный создатель
class PaymentFactory(ABC):
    @abstractmethod
    def create_payment(self):
        pass
    # Метод, использующий фабричный метод
    def process_payment(self, amount):
        payment = self.create_payment()
        payment.pay(amount)

# фабрика 1
class CardPaymentFactory(PaymentFactory):
    def create_payment(self):
        return CardPayment()

# фабрика 2
class WalletPaymentFactory(PaymentFactory):
    def create_payment(self):
        return WalletPayment()

card_factory = CardPaymentFactory()
wallet_factory = WalletPaymentFactory()
card_factory.process_payment(5000)
wallet_factory.process_payment(2500)
