# Реализация паттерна Builder
class Order:
    def __init__(self):
        self.product = None
        self.quantity = 1
        self.address = None
        self.payment_method = None
        self.comment = None
    def __str__(self):
        return (
            f"Заказ:\n"
            f"Товар: {self.product}\n"
            f"Количество: {self.quantity}\n"
            f"Адрес доставки: {self.address}\n"
            f"Способ оплаты: {self.payment_method}\n"
            f"Комментарий: {self.comment}"
        )

# Строитель
class OrderBuilder:
    def __init__(self):
        self.order = Order()
    def set_product(self, product):
        self.order.product = product
        return self
    def set_quantity(self, quantity):
        self.order.quantity = quantity
        return self
    def set_address(self, address):
        self.order.address = address
        return self
    def set_payment_method(self, payment_method):
        self.order.payment_method = payment_method
        return self
    def set_comment(self, comment):
        self.order.comment = comment
        return self
    def build(self):
        if not self.order.product:
            raise ValueError("Не указан товар")
        if not self.order.address:
            raise ValueError("Не указан адрес доставки")
        if self.order.quantity <= 0:
            raise ValueError("Количество должно быть положительным")
        return self.order

# Директор
class OrderDirector:
    def __init__(self, builder):
        self.builder = builder
    def construct_standard_order(self):
        return (
            self.builder
            .set_product("Ноутбук")
            .set_quantity(1)
            .set_address("Москва, ул. Ленина, 10")
            .set_payment_method("Банковская карта")
            .set_comment("Доставить после 18:00")
            .build()
        )

builder = OrderBuilder()
director = OrderDirector(builder)
order = director.construct_standard_order()
print(order)
