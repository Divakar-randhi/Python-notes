# classes examples in python 

class Dog:
    def __init__(self, name, age): #  constructor, and __init__ is a special method
        self.name = name
        self.age = age

    def bark(self):
        print(f"{self.name} is barking")

    def get_age(self):
        return self.age

    def set_age(self, age):
        self.age = age
        print(f"{self.name} is {self.age} years old")

dog1 = Dog("Tommy", 3)

dog2 = Dog("Jerry", 5)

dog3 = Dog("Max", 7)

dog4 = Dog("Buddy", 9)