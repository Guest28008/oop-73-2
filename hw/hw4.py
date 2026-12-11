rates = {
    "KGS": 1,
    "USD": 89,
    "EUR": 96,
    "RUB": 1.2
}


class Money:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def convert_to_kgs(self):
        kgs = self.amount * rates[self.currency]
        return Money(round(kgs, 2), "KGS")

    def __add__(self, other):
        if self.currency == other.currency:
            return Money(self.amount + other.amount, self.currency)
        total = self.convert_to_kgs().amount + other.convert_to_kgs().amount
        return Money(round(total, 2), "KGS")

    def __sub__(self, other):
        if self.currency == other.currency:
            return Money(self.amount - other.amount, self.currency)
        total = self.convert_to_kgs().amount - other.convert_to_kgs().amount
        return Money(round(total, 2), "KGS")

    def __mul__(self, number):
        return Money(round(self.amount * number, 2), self.currency)

    def __truediv__(self, number):
        if number == 0:
            return "Ошибка: на ноль делить нельзя!"
        return Money(round(self.amount / number, 2), self.currency)

    def __str__(self):
        if self.amount == int(self.amount):          # 50.0 -> 50
            return f"{int(self.amount)} {self.currency}"
        return f"{self.amount} {self.currency}"


money1 = Money(100, "USD")
money2 = Money(5000, "KGS")
money3 = Money(50, "USD")
money4 = Money(1000, "RUB")

print("money1:", money1)
print("money2:", money2)
print()

print("Конвертация:", money1, "->", money1.convert_to_kgs())
print("Конвертация:", money4, "->", money4.convert_to_kgs())
print()

print("Сложение (разные валюты):", money1 + money2)
print("Сложение (одна валюта):", money1 + money3)
print("Вычитание (разные валюты):", money1 - money2)
print("Вычитание (одна валюта):", money1 - money3)
print()

print("Умножение:", money1 * 3)
print("Деление:", money1 / 2)
print("Деление:", money1 / 3)
print("Деление на ноль:", money1 / 0)