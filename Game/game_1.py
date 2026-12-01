from abc import ABC, abstractmethod


class Character (ABC):
	def __init__ (self, name: str, hp: int, level: int = 1):
		self.name = name
		self.hp = hp
		self.max_hp = hp.copy ()
		self.level = level

	@abstractmethod
	def attac (self, target):
        super().__init__
		pass

	@abstractmethod
	def take_damage (self, amount):
        super(self).__init__()
        if self.hp - amount > 0:
		    self.hp -= amount
        else:
            print("Вас убили")

	# добавить проверку на отрицательные числа иначе убит

	def heal (self, amount):
		if self.hp + amount <= self.max_hp:
			self.hp += amount
		else:
			self.hp = self.max_hp

	def level_up (self):
		self.level += 1
		self.hp = self.hp * 1, 2

	def is_alive (self):
		return bool

	def __str__ (self):
		pass


class MageMixin:
	def __init__ (self, mana: int, max_mana: int):
		super ().__init__ ()
		self.mana = mana
		self.max_mana = max_mana

	def cast_spell (self, target):
		self.mana -= 20
		# еще дописать функционал с уровнем и восстановлением маны
		if self.level == 1:
			pass

	def restore_mana (self, amount):

		if self.mana < amount:
			print ("Не хватает маны")
		else:
			pass
	# Дописать функционал атаки


class WarriorMixin:
	def __init__ (self, armor):
		super ().__init__ ()
		self.armor = armor

	def take_damage (self, amount):
		self.hp -= amount

	# проверить что бы не меньше одного

	def berserk (self):
		count = 0
		# что то надо будет дописать
		if count <= 3:
			self.attac += self.attac
			self.armor = self.armor / 2


class Warrior (Character, WarriorMixin):
	def __init__ (self):
		super ().__init__ (self)
		self.damage = 10 + self.level * 2


class Mage (Character, MageMixin):
	def __init__ (self):
		super ().__init__ (self)
		self.damage = 5 + self.level





p = Paladin ("Артур", hp = 120, mana = 60)
m = Mage ("Мерлин", hp = 80, mana = 100)
