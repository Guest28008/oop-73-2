# | Метод         | Что делает                |
# | ------------- | ------------------------- |
# | `__init__`    | конструктор               |
# | `__str__`     | вывод через `print()`     |
# | `__repr__`    | отображение объекта       |
# | `__len__`     | `len(obj)`                |
# | `__getitem__` | `obj[key]`                |
# | `__call__`    | вызов объекта как функции |
# | `__eq__`      | `==`                      |
# | `__lt__`      | `<`                       |
# | `__gt__`      | `>`                       |


# | Оператор | Магический метод | Пример   |
# | -------- | ---------------- | -------- |
# | `+`      | `__add__`        | `a + b`  |
# | `-`      | `__sub__`        | `a - b`  |
# | `*`      | `__mul__`        | `a * b`  |
# | `/`      | `__truediv__`    | `a / b`  |
# | `//`     | `__floordiv__`   | `a // b` |
# | `%`      | `__mod__`        | `a % b`  |

class Test:
    # NameClass()
    def __init__(self, value):
        self.value = value

    def __str__(self):
        """Print"""
        return f"{self.value}"

    def __add__(self, other):
        """+"""
        return self.value + other.value


my_int_1 = Test(123)
my_int_2 = Test(321)
int_1 = 123
int_2 = 123

sum_int = my_int_1 + my_int_2
# print(sum_int)

class Money:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency
        self.view_count = 0

    # def __conver(self):

    def __add__(self, other):
        """+"""
        if type(self) == type(other):
            return self.amount + other.amount
        return "Fail"

    def __call__(self, *args, **kwargs):
        self.view_count += 1
        print("Новый просмотр!!")


usd = Money(100, "USD")
som = Money(usd, "SOM")
total_balance = usd + som
# print(total_balance)

# usd()
# usd()
# usd()
# usd()
# usd()
# usd()
# print(usd.view_count)

# just_method(self)
# _just_method(self)
# __just_method(self)
# @abstracktmethod
# just_method(self)
# @statictmethod
# @classmethod
# @propertymethod

# class Add:
#
#     def __init__(self, value):
#         self.value = value
#
#     def just_method(self):
#         """"""
#
#     @staticmethod
#     def add_to_int(a, b):
#         print(a + b)
#
# test_obj = Add(123)
#
# Add.add_to_int(123, 123)
# test_obj.add_to_int(11, 11)


class BankAccount:
    # Атрибуты класса
    bank_name = "Kompanion"
    def __init__(self, login, password, balance):
        # Атрибуты объекта класса
        self.login = login
        self.password = password
        self.balance = balance

    def get_balance(self):
        print(f"{self.balance}")

    @classmethod
    def get_bank_name(cls):
        print(cls.bank_name)

# BankAccount.get_bank_name()

class User:

    def __init__(self, first_name, last_name):
        self._password = 123
        self.__balance = 123
        self.first_name = first_name
        self.last_name = last_name

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def balance(self):
        return self.__balance

john = User("John", "Doe")

# print(john.full_name)