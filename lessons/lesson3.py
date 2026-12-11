#инкапсуляция

#инкапсуляция это public, _protected, __private
#public and private используется только в данном классе, внекласса этот метод не работает

#абстракция
import string
import random
from pydoc import text


class BankAccount:
    def __init__(self, name, balance, password):
        self.name = name  # открытый
        self._balance = balance  # protected
        self.__password = password  # private

    def login(self, password):
        if self.__password == password:
            print("Вы вошли!")
        else:
            print("Не верный пароль!")

    def get_balance(self, password):
        if self.__password == password:
            return self._balance
        else:
            return "Не верный пароль!"

    def __random_pass(self):
        chart = string.ascii_letters + string.digits
        password = ''.join(random.choice(chart) for _ in range(6))
        return password

    def get_new_pass(self):
        return self.__random_pass()

    def get_account(self):
        return f"{self.name}, {self._balance}, {self.__password}"


bektur = BankAccount("Bektur", 1000, "dev8648")
# print(BankAccount.login(bektur, "dev8648"))
# print(BankAccount.get_balance(bektur, "dev86482"))
# print(BankAccount.get_new_pass(bektur))


# print(BankAccount.get_account(bektur))


# print(f"Твое имя - {bektur.name}\nТвой баланс {bektur._balance}\nТвой пароль {bektur.__password}")


from abc import ABC, abstractmethod


class Animal(ABC):
    """Абстрактный класс для создания животных"""

    @abstractmethod
    def make_sound(self):
        pass

    @abstractmethod
    def move(self):
        pass

    def eat(self):
        pass


class Dog(Animal):

    def make_sound(self):
        return "GAV GAV"

    def move(self):
        return "Step"


gufi = Dog()


#
# print(gufi.make_sound())
# print(gufi.move())


class SmsSend(ABC):

    @abstractmethod
    def send_otp(self):
        pass


class KGSms(SmsSend):

    def send_otp(self):
        text = "<text>hello</text>"
        phone = "<phone>=+996779{number}</phone>"
        # self.send(text, phone)


class RUSms(SmsSend):
    def __init__(self):
        self.text = text

    def send_sms(self):
        pass

    def send_otp(self):
        data = {
            "text": self.text,
            "phone": "+7925{number}"
        }
        self.send_sms()