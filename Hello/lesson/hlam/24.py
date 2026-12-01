from typing import Protocol


class Animal:
	def __index__ (self, name, color):
		self.name = name
		self.color = color
		return name, color


class Dog (Animal):
	def __init__(self):
		super().__init__(self, name, color)

    def eat (self):
		return 'Корм'


d = Dog ('Кусь', 'Белый')

print(d.name, d.color, d.eat())



