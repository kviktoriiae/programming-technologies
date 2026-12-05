# Реализация паттерна Singleton 
class ShopConfig:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.shop_name = "TechStore"
            cls._instance.currency = "RUB"
        return cls._instance

    def get_info(self):
        return f"Магазин: {self.shop_name}, валюта: {self.currency}"

config1 = ShopConfig()
config2 = ShopConfig()

print(config1.get_info())
print(config2.get_info())
print("Один экземпляр:", config1 is config2)
config1.currency = "USD"
print("Валюта второго объекта:", config2.currency)
