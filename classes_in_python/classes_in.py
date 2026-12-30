# Classes in python with detailed explaination and detailed examples

# class is a blueprint for creating objects (a particular data structure)
# class is a user defined data type

# example of class
class Dog:
    def __init__(self, name, age): #  constructor, and __init__ is a special method

        """Initialize a new instance of the class.
        
        Args:
            name (str): The name of the instance.
            age (int): The age of the instance.
        """
        self.name = name  # Instance variable to store the name
        self.age = age

    def bark(self):
        print(f"{self.name} is barking")

    def get_age(self):
        return self.age

    def set_age(self, age):
        self.age = age


# creating an object of the class
dog1 = Dog("Tommy", 3)
dog1.bark()
print(dog1.get_age())
dog1.set_age(4)
print(dog1.get_age())
# output
# Tommy is barking
# 3
# 4
# we can also create multiple objects of the class
dog2 = Dog("Jerry", 5)
dog2.bark()
print(dog2.get_age())
dog2.set_age(6)
print(dog2.get_age())
# output
# Jerry is barking
# 5
# 6
# we can also create multiple objects of the class with different attributes
dog3 = Dog("Max", 7)
dog3.bark()
print(dog3.get_age())
dog3.set_age(8)
print(dog3.get_age())
# output
# Max is barking
# 7
# 8

# we can also create multiple objects of the class with different attributes and methods
dog4 = Dog("Buddy", 9)
dog4.bark()
print(dog4.get_age())
dog4.set_age(10)
print(dog4.get_age())
# output
# Buddy is barking
# 9
# 10
# we can also create multiple objects of the class with different attributes and methods and also with different values
dog5 = Dog("Charlie", 11)
dog5.bark()
print(dog5.get_age())
dog5.set_age(12)
print(dog5.get_age())
# output
# Charlie is barking
# 11
# 12

# we can also create multiple objects of the class with different attributes and methods and also with different values and also with different values
dog6 = Dog("Rocky", 13)
dog6.bark()
print(dog6.get_age())
dog6.set_age(14)
print(dog6.get_age())
# output
# Rocky is barking
# 13
# 14
# we can also create multiple objects of the class with different attributes and methods and also with different values and also with different values and also with different values
dog7 = Dog("Buddy", 15)
dog7.bark()
print(dog7.get_age())
dog7.set_age(16)
print(dog7.get_age())
# output
# Buddy is barking
