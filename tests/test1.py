class Hero:
    def __init__(self, name, lvl, hp):
        self.name = name
        self.lvl = lvl
        self.hp = hp

    def action(self):
        print(f"{self.name} готов к бою!")

class MageHero(Hero):
    def __init__(self, name, lvl, hp, mp):
        super().__init__(name, lvl, hp)
        self.mp = mp

    def action(self):
        print(f"Маг {self.name} кастует заклинание! MP: {self.mp}")

class WarriorHero(Hero):
    def __init__(self, name, lvl, hp):
            super().__init__(name, lvl, hp)

    def action(self):
            print(f"Воин {self.name} рубит мечом! Уровень: {self.lvl}")

    def action(self):
        print(f"Воин {self.name} рубит мечом! Уровень: {self.lvl}")


class BankAccount:
    bank_name = 'Simba'
    def __init__(self, hero, balance, password):
        self.hero = hero
        self._balance = balance
        self.__password = password


    def login(self, password):
            return password == self.__password

    @property
    def full_info(self):
        return (f"Герой: {self.hero.name}, уровень: {self.hero.lvl}, "
                f"баланс: {self._balance} SOM")

    def get_bank_name(self):
        return self.bank_name

    def bonus_for_lvl(self):
        return self.hero.lvl * 10

    def __str__(self):
        return f"{self.hero.name} | Баланс: {self._balance} SOM"

    def __add__(self, other):
        if type(self.hero) != type(other.hero):
            return "Ошибка! Нельзя сложить счета героев разных классов!"
        return self._balance + other._balance

    def __eq__(self, other):
        return (type(self.hero) == type(other.hero)
                and self.hero.lvl == other.hero.lvl)


#герои
mage1 = MageHero("Merlin", 50, 100, 150)
mage2 = MageHero("Merlin", 50, 100, 150)
warrior = WarriorHero("Conan", 50, 200)

mage1.action()
warrior.action()

#счета
acc1 = BankAccount(mage1, 5000, "123")
acc2 = BankAccount(mage2, 3000, "456")
acc3 = BankAccount(warrior, 5000, "789")

print(acc1)
print(acc2)

print("Банк:", acc1.get_bank_name())
print("Бонус за уровень:", acc1.bonus_for_lvl(), "SOM")

print()

print("Сумма счетов двух магов:", acc1 + acc2)
print(acc1 + acc3)

print()
print("Mage1 == Mage2 ?", acc1 == acc2)
print("Mage1 == Warrior ?", acc1 == acc3)








