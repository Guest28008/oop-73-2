from abc import ABC, abstractmethod


class Hero(ABC):
    def __init__(self, name, level, health, strength):
        self.name = name
        self.level = level
        self.__health = health
        self.strength = strength

    def greet(self):
        print(f"Привет, я {self.name}, мой уровень {self.level}")

    def rest(self):
        print(f"{self.name} отдыхает")
        self.__health += 1

    def get_health(self):
        return self.__health

    @abstractmethod
    def attack(self):
        pass


class Warrior(Hero):
    def attack(self):
        print("Воин атакует мечом")


class Mage(Hero):
    def attack(self):
        print("Маг использует магию")


class Assassin(Hero):
    def attack(self):
        print("Ассасин атакует из-под тишка")


warrior = Warrior("Conan", 50, 200, 90)
mage = Mage("Merlin", 45, 120, 40)
assassin = Assassin("Ezio", 48, 150, 70)

heroes = [warrior, mage, assassin]

for hero in heroes:
    hero.greet()
    hero.attack()
    print("Здоровье до отдыха:", hero.get_health())
    hero.rest()
    print("Здоровье после отдыха:", hero.get_health())
    print()