from abc import ABC, abstractmethod


class Character(ABC):
    def __init__(self, name: str, hp: int, level: int = 1, **kwargs):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.level = level
        super().__init__(**kwargs)

    @abstractmethod
    def attack(self, target):
        pass

    @abstractmethod
    def take_damage(self, amount):
        if amount > 0:
            if self.hp - amount > 0:
                self.hp -= amount
            else:
                self.hp = 0
        else:
            return "Урон не может быть отрицательным"

    # добавить проверку на отрицательные числа иначе убит

    def heal(self, amount):
        if self.hp + amount <= self.max_hp:
            self.hp += amount
        else:
            self.hp = self.max_hp

    def level_up(self):
        self.level += 1
        self.max_hp = int(self.max_hp * 1.2)
        self.hp = self.max_hp

    def is_alive(self):
        return self.hp > 0

    def __str__(self):
        return f"{self.name} | {self.level} | {self.hp}/{self.max_hp}"


class MageMixin:
    def __init__(self, mana: int, **kwargs):
        super().__init__(**kwargs)
        self.mana = mana
        self.max_mana = mana

    def cast_spell(self, target):
        if self.mana >= 20:
            self.mana -= 20
        else:
            print("Недостаточно маны")
            return

        mag_damage = 15 + self.level * 4
        target.take_damage(mag_damage)

    def restore_mana(self, amount):
        if amount > 0:

            if self.mana + amount <= self.max_mana:
                self.mana += amount
            else:
                self.mana = self.max_mana


class WarriorMixin:
    def __init__(self, armor: int = 10, **kwargs):
        super().__init__(**kwargs)
        self.armor = armor
        self.berserk_turns = 0

    def take_damage(self, amount):

        if amount <= 0:
            return

        if self.berserk_turns > 0:
            effective_armor = self.armor // 2

        else:
            effective_armor = self.armor

        damage = max(amount - effective_armor, 1)
        self.hp = max(self.hp - damage, 0)

    def berserk(self):
        self.berserk_turns = 3


class Warrior(Character, WarriorMixin):
    def __init__(self, name: str, hp: int, armor: int = 10, level: int = 1, **kwargs):
        super().__init__(name=name, hp=hp, armor=armor, level=level, **kwargs)

    def attack(self, target):
        damage = 10 + self.level * 2
        if self.berserk_turns > 0:
            damage *= 2
            self.berserk_turns -= 1
        target.take_damage(damage)

    def take_damage(self, amount):
        WarriorMixin.take_damage(self, amount)


class Mage(Character, MageMixin):
    def __init__(self, name: str, hp: int, mana: int, level: int = 1, **kwargs):
        super().__init__(name=name, hp=hp, mana=mana, level=level, **kwargs)

    def attack(self, target):
        self.damage = 5 + self.level * 3
        target.take_damage(self.damage)
        self.restore_mana(5)

    def take_damage(self, amount):
        super().take_damage(amount)


class Paladin(Warrior, MageMixin):
    def __init__(
        self, name: str, hp: int, mana: int, armor: int = 5, level: int = 1, **kwargs
    ):
        super().__init__(
            name=name, hp=hp, mana=mana, armor=armor, level=level, **kwargs
        )

    def attack(self, target):
        self.damage = 8 + self.level * 2
        if self.berserk_turns > 0:
            self.damage *= 2
            self.berserk_turns -= 1
        target.take_damage(self.damage)
        self.restore_mana(5)

    def cast_spell(self, target):
        if self.mana >= 20:
            super().cast_spell(target)
            self.heal(10)
        else:
            print("Маны не достаточно")


class BattleMage(Mage, WarriorMixin):
    def __init__(self, name: str, hp: int, mana: int, armor: int = 3, level: int = 1, **kwargs):
        super().__init__(name=name, hp=hp, mana=mana, armor=armor, level=level, **kwargs)

    def attack(self, target):
        self.damage = 7 + self.level * 3
        
        if self.berserk_turns > 0:
            self.damage *= 2
            self.berserk_turns -= 1
        target.take_damage(self.damage)
        self.restore_mana(5)

    def take_damage(self, amount):
            WarriorMixin.take_damage(self, amount)

p = Paladin("Артур", hp=120, mana=60)
m = Mage("Мерлин", hp=80, mana=100)

print(p)  # Paladin(Артур, lvl=1, hp=120/120, mana=60/60, armor=5)
m.attack(p)  # Мерлин атакует Артура на 8 урона (с учётом брони)
p.cast_spell(m)  # Артур кастует заклинание на Мерлина...
# ...и лечится на 10 HP

print(Paladin.__mro__)
print(BattleMage.__mro__) # порядок разрешения методов

# Полиморфный бой
fighters = [
    Warrior("Бьорн", 100),
    Mage("Гэндальф", 70, 100),
    Paladin("Артур", 120, 60),
    BattleMage("Элен", 90, 80),
]
for a in fighters:
    for b in fighters:
        if a is not b:
            a.attack(b)
