from abc import ABC, abstractmethod
class OrderRequest:
    def __init__(self, product_available, payment_confirmed, address):
        self.product_available = product_available
        self.payment_confirmed = payment_confirmed
        self.address = address
# Интерфейс обработчика
class Handler(ABC):
    def __init__(self):
        self.next_handler = None
    def set_next(self, handler):
        self.next_handler = handler
        return handler
    @abstractmethod
    def handle(self, request):
        pass
    def pass_to_next(self, request):
        if self.next_handler:
            return self.next_handler.handle(request)
        return True

# Обработка 1: проверка наличия товара
class StockHandler(Handler):
    def handle(self, request):
        print("Проверка наличия товара...")
        if not request.product_available:
            print("Ошибка: товара нет в наличии.")
            return False
        print("Товар есть в наличии.")
        return self.pass_to_next(request)

# Обработка 2: проверка оплаты
class PaymentHandler(Handler):
    def handle(self, request):
        print("Проверка оплаты...")
        if not request.payment_confirmed:
            print("Ошибка: оплата не подтверждена.")
            return False
        print("Оплата подтверждена.")
        return self.pass_to_next(request)

# Обработка 3: проверка адреса
class AddressHandler(Handler):
    def handle(self, request):
        print("Проверка адреса доставки...")
        if not request.address:
            print("Ошибка: адрес доставки не указан.")
            return False
        print(f"Адрес подтвержден: {request.address}")
        return self.pass_to_next(request)

# создание цепочки обработчиков
stock_handler = StockHandler()
payment_handler = PaymentHandler()
address_handler = AddressHandler()
stock_handler.set_next(payment_handler).set_next(address_handler)

print("Успешное оформление заказа:")
request1 = OrderRequest(
    product_available=True,
    payment_confirmed=True,
    address="Москва, ул. Ленина, 10"
)
result = stock_handler.handle(request1)
if result:
    print("Заказ успешно оформлен!")
print("\nОформление заказа с ошибкой:")

request2 = OrderRequest(
    product_available=True,
    payment_confirmed=False,
    address="Москва, ул. Ленина, 10"
)
result = stock_handler.handle(request2)
if result:
    print("Заказ успешно оформлен!")
else:
    print("Не удалось оформить заказ.")
