from abc import ABC, abstractmethod
import inspect
class Animal():
    def __init__(self, name, habitat):
        self.name = name
        self.habitat= habitat

    def display(self):
        print(f"Name: {self.name} | Habitat: {self.habitat}")

class Dog(Animal):
    def __init__(self, name, habitat, breed):
        Animal.__init__(self, name, habitat)

        self.breed= breed
    def speak(self):
        super().display()
        print(f"{self.name} ({self.breed}) says: Woof! Woof!")

class Parrot(Animal):
    def __init__(self, name, habitat, phrase):
        super().__init__(name, habitat)
        if phrase == "":
            phrase = "hello"
        self.phrase = phrase

    def speak(self):
        print(f"{self.name} says: {self.phrase}!")

dog=Dog("husky", "home", "Siberian Husky")
dog.speak()

parrot=Parrot("polly", "home", "hello")
parrot.speak()