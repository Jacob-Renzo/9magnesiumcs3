class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        pass

    def make_sound(self):
        pass

class Lion(Animal):
    def eat(self):
        print(self.name, " eats fresh meat. ")

    def make_sound(self):
        print(self.name, " roars loudly. ")

class Elephant(Animal):
    def eat(self):
        print(self.name, " eats grass and fruits. ")

    def make_sound(self):
        print(self.name, " trumpets. ")


class Monkey(Animal):
    def eat(self):
        print(self.name, " eats bananas. ")

    def make_sound(self):
        print(self.name, " chatters. ")

lion = Lion("Simba")
elephant = Elephant("Dumbo")
monkey = Monkey("George")

animal = [lion, elephant, monkey]

for animals in animal:
    animals.eat()
    animals.make_sound()