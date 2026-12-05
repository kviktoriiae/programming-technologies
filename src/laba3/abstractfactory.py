# Реализация паттерна Abstract Factory 
from abc import ABC, abstractmethod
# Абстрактный продукт A
class Button(ABC):
    @abstractmethod
    def render(self):
        pass

# продукты A
class WindowsButton(Button):
    def render(self):
        print("Создана кнопка Windows")

class MacButton(Button):
    def render(self):
        print("Создана кнопка macOS")

# Абстрактный продукт B
class TextField(ABC):
    @abstractmethod
    def render(self):
        pass


# продукты B
class WindowsTextField(TextField):
    def render(self):
        print("Создано текстовое поле Windows")

class MacTextField(TextField):
    def render(self):
        print("Создано текстовое поле macOS")

# Интерфейс 
class GUIFactory(ABC):
    @abstractmethod
    def create_button(self):
        pass
    @abstractmethod
    def create_text_field(self):
        pass

# фабрика Windows
class WindowsFactory(GUIFactory):
    def create_button(self):
        return WindowsButton()
    def create_text_field(self):
        return WindowsTextField()

# фабрика macOS
class MacFactory(GUIFactory):
    def create_button(self):
        return MacButton()
    def create_text_field(self):
        return MacTextField()

# Класс приложения, использующий фабрики
class Application:
    def __init__(self, factory):
        self.button = factory.create_button()
        self.text_field = factory.create_text_field()
    def render(self):
        self.button.render()
        self.text_field.render()

print("Интерфейс Windows:")
app1 = Application(WindowsFactory())
app1.render()
print("\nИнтерфейс macOS:")
app2 = Application(MacFactory())
app2.render()
