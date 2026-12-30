# inheritence in python
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def speak(self):
        print("I am an animal")

class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

    def speak(self):
        print("I am a dog")

dog1 = Dog("Tommy", 3, "Labrador")
dog1.speak()
# I am a dog
# dog1 is an instance of Dog class
# dog1 is also an instance of Animal class
# dog1 is an instance of object class
# dog1 is an instance of any class that is a subclass of Animal class
# dog1 is an instance of any class that is a subclass of object class
# dog1 is an instance of any class that is a subclass of any class that is a subclass of object class
# dog1 is an instance of any class that is a subclass of any class that is a subclass of any class that is a subclass of object class
# dog1 is an instance of any class that is a subclass of any class that is a subclass of any class that is a subclass of any class that is a subclass of object class

# dog1 is an instance of any class that is a subclass of any class that is a subclass of any class that is a subclass of any class that is a subclass of any class that is a subclass of object class
