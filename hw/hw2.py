class Hero:
    def __init__(self, name, lvl, hp, strength):
        self.hero_name = name
        self.hero_lvl = lvl
        self.hero_hp = hp
        self.hero_strength = strength

    def greet(self):
        print(f"Hi, I'm {self.hero_name}, my lvl is {self.hero_lvl}!")

    def attack(self):
        print(f'{self.hero_name} attacks')
        self.hero_hp -= 10
        self.hero_strength -= 100

    def rest(self):
        print(f'{self.hero_name} rests')
        self.hero_hp += 10
        self.hero_strength += 100

class Warrior(Hero):
     def __init__(self, name, lvl, hp, strength, stamina):
        super().__init__(name, lvl, hp, strength)
        self.stamina = stamina

     def attack(self):
        print('Warrior attacks with sword!')
        self.stamina -= 10


class Mage(Hero):
    def __init__(self, name, lvl, hp, strength, mana):
        super().__init__(name, lvl, hp, strength)
        self.mana = mana

    def attack(self):
        print('Magician casts a spell!')
        self.mana -= 10


class Assassin(Hero):
    def __init__(self, name, lvl, hp, strength, stealth):
        super().__init__(name, lvl, hp, strength)
        self.stealth = stealth

    def attack(self):
        print('Assassin attacks from under the silence! ')
        self.stealth -= 10


warrior = Warrior("Warrior", 100, 100, 100, 100)
mage = Mage("Mage", 100, 100, 100, 100)
assassin = Assassin("Assassin", 100, 100, 100,100)

heroes = {"Warrior": warrior, "Mage": mage, "Assassin": assassin}

beats = {
    "Warrior": "Assassin",   #камень бьет ножницы
    "Assassin": "Mage",      #ножницы бьют бумагу
    "Mage": "Warrior",       #бумага бьет камень
}

choice = input("Choose the character:\nWarrior / Mage / Assassin\n").strip().capitalize()
enemy_choice = input("Choose the enemy:\nWarrior / Mage / Assassin\n").strip().capitalize()

if choice not in heroes or enemy_choice not in heroes:
    print("Invalid choice!")
else:
    player = heroes[choice]
    enemy = heroes[enemy_choice]

    print(f"\nYour choice: {player.hero_name}")
    print(f"The enemy: {enemy.hero_name}\n")

    player.attack()
    enemy.attack()

    print()

    if choice == enemy_choice:
        print("Draw!")
    elif beats[choice] == enemy_choice:
        print(f"{player.hero_name} win!")
    else:
        print(f"{enemy.hero_name} win!")

