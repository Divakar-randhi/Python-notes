#encapsulation in python with proper examples and clear explanation and detailed explained 
#encapsulation is the process of wrapping the data and functions that manipulate the data into a single unit called class
#encapsulation is used to hide the internal details of the class and provide a public interface to interact with the class
#encapsulation is used to protect the data from being modified directly and to ensure that the data is accessed and modified in a controlled manner
#encapsulation is used to achieve data hiding and data abstraction in python

# examples of encapsulation in python
# 1. using public and private variables
# 2. using getter and setter methods
# 3. using property decorators

# example 1: using public and private variables
class Animal:
    def __init__(self, name, age):
        self.name = name
        self._age = age

    def speak(self):
        print(f"{self.name} is speaking")

dog1 = Animal("Tommy", 3)
dog1.speak()
print(dog1.name)
# print(dog1._age) # this will raise an error because _age is a private variable

# example 2: using getter and setter methods
class Animal:
    def __init__(self, name, age):
        self.name = name
        self._age = age

    def speak(self):
        print(f"{self.name} is speaking")

    def get_age(self):
        return self._age

    def set_age(self, age):
        self._age = age

dog1 = Animal("Tommy", 3)
dog1.speak()
print(dog1.get_age())
dog1.set_age(4)
print(dog1.get_age())

# example 3: using property decorators
class Animal:
    def __init__(self, name, age):
        self.name = name
        self._age = age

    def speak(self):
        print(f"{self.name} is speaking")

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, age):
        self._age = age

dog1 = Animal("Tommy", 3)
dog1.speak()
print(dog1.age)
dog1.age = 4
print(dog1.age)
# this is the end of the encapsulation in python


