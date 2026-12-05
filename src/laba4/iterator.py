class ProductCatalog:
    def __init__(self, products):
        self.products = products
    def __iter__(self):
        return ProductIterator(self.products)

# итератор
class ProductIterator:
    def __init__(self, products):
        self.products = products
        self.position = 0
    def __iter__(self):
        return self
    def __next__(self):
        if self.position < len(self.products):
            product = self.products[self.position]
            self.position += 1
            return product
        raise StopIteration

# каталог
products = [
    "Ноутбук",
    "Смартфон",
    "Наушники",
    "Клавиатура",
    "Мышь"
]
catalog = ProductCatalog(products)
# перебор товаров
print("Каталог товаров:")
for product in catalog:
    print(product)
#ручное управления итератором
print("\nРучное использование итератора:")
iterator = iter(catalog)
print(next(iterator))
print(next(iterator))
print(next(iterator))
