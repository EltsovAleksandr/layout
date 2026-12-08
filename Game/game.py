from abc import ABC, abstractmethod


class Character(ABC):
    def __init__(self, name: str, hp: int, level: int = 1, **kwargs):
        self.name = name
        self.max_hp = max(0, hp)
        self.hp = hp
        self.level = level
        super().__init__(**kwargs)

    def __str__(self):
        return f"{self.name} | {self.level} | {self.hp}/{self.max_hp}"

    def __eq__(self, other):
        if isinstance(other, Character):
            return self.level == other.level
        return NotImplemented

    def __lt__(self, other):
        if isinstance(other, Character):
            return self.level < other.level
        return NotImplemented

    @abstractmethod
    def attack(self, target):
        pass

    @abstractmethod
    def take_damage(self, amount):
        if amount > 0:
            self.hp -= amount


    @property
    def hp(self):
        return self._hp

    @hp.setter
    def hp(self, value):
        self._hp = max(0, min(value, self.max_hp))

    def heal(self, amount):
        if amount > 0:
            self.hp += amount

    def level_up(self):
        self.level += 1
        self.max_hp = int(self.max_hp * 1.2)
        self.hp = self.max_hp

    def is_alive(self):
        return self.hp > 0

    def __add__(self, other):
        if isinstance(other, Character):
            new_name = self.name + "_" + other.name
            new_hp = self.hp + other.hp
            new_level = (self.level + other.level) // 2

            if self.level >= other.level:
                new_class = type(self)
            else:
                new_class = type(other)

            params = {"name": new_name, "hp": new_hp, "level": new_level}

            if issubclass(new_class, MageMixin):
                params["mana"] = 100
            if issubclass(new_class, WarriorMixin):
                params["armor"] = 10
            return new_class(**params)
        return NotImplemented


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
        self.hp -= damage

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
    def __init__(
        self, name: str, hp: int, mana: int, armor: int = 3, level: int = 1, **kwargs
    ):
        super().__init__(
            name=name, hp=hp, mana=mana, armor=armor, level=level, **kwargs
        )

    def attack(self, target):
        self.damage = 7 + self.level * 3

        if self.berserk_turns > 0:
            self.damage *= 2
            self.berserk_turns -= 1
        target.take_damage(self.damage)
        self.restore_mana(5)

    def take_damage(self, amount):
        WarriorMixin.take_damage(self, amount)


w = Warrior("Бьорн", 100, level=2)
m = Mage("Мерлин", 80, 100, level=4)
p = Paladin("Артур", 120, 60, level=6)

hybrid = m + p

print(hybrid)
print(type(hybrid))
print(hybrid.hp, hybrid.mana, hybrid.level)

# p.take_damage(30)
# p.cast_spell(m)
# print(p.name, p.hp, p.mana)
# print(m.name, m.hp, m.mana)
# print (Paladin.__mro__)
# print (BattleMage.__mro__)  # порядок разрешения методов


def can_cast(char):
    return isinstance(char, MageMixin)


# Полиморфный бой
# fighters = [
# 	Warrior ("Бьорн", 100),
# 	Mage ("Гэндальф", 70, 100),
# 	Paladin ("Артур", 120, 60),
# 	BattleMage ("Элен", 90, 80),
# ]

# for name in fighters:
# 	print(f'{name.name}: {can_cast(name)}')


# for a in fighters:
# 	for b in fighters:
# 		if a is not b and a.is_alive() and b.is_alive():
# 			a.attack (b)


# status = [f'{i.name}: {"Жив"  if i.is_alive() else "Мертв"}' for i in fighters]
# print(*status, sep=", ")


# for name in fighters:
# 	print(name)
