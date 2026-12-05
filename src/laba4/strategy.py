from abc import ABC, abstractmethod
# Интерфейс стратегии
class DeliveryStrategy(ABC):
    @abstractmethod
    def calculate_cost(self, order_amount):
        pass
# стратегия 1
class StandardDelivery(DeliveryStrategy):
    def calculate_cost(self, order_amount):
        return 300
# стратегия 2
class ExpressDelivery(DeliveryStrategy):
    def calculate_cost(self, order_amount):
        return 600
# стратегия 3
class PickupDelivery(DeliveryStrategy):
    def calculate_cost(self, order_amount):
        return 0

# Контекст
class Order:
    def __init__(self, order_amount, delivery_strategy):
        self.order_amount = order_amount
        self.delivery_strategy = delivery_strategy
    def set_delivery_strategy(self, delivery_strategy):
        self.delivery_strategy = delivery_strategy
    def calculate_total(self):
        delivery_cost = self.delivery_strategy.calculate_cost(
            self.order_amount
        )
        return self.order_amount + delivery_cost
    def show_order(self):
        print(f"Стоимость товаров: {self.order_amount} руб.")
        print(f"Итоговая стоимость: {self.calculate_total()} руб.")

order = Order(5000, StandardDelivery())
print("Стандартная доставка:")
order.show_order()
print("\nЭкспресс-доставка:")
order.set_delivery_strategy(ExpressDelivery())
order.show_order()
print("\nСамовывоз:")
order.set_delivery_strategy(PickupDelivery())
order.show_order()
