from typing import Protocol


class Animal:
    def __index__(self, name, color):
        self.name = name
        self.color = color
        return name, color

class Dog(Animal):
    def eat(self):
        return 'Корм'


d = Dog('Кусь')

print()



