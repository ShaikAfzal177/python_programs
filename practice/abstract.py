from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("bow")
class Cat(Animal):
    def sound(self):
        print("meow")
def animal_make_sound(animal):
    animal.sound()

a=Cat()
a.sound()
c= Dog()
b=animal_make_sound(c)
