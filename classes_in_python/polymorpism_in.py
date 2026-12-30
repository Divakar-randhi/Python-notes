#polymorpism in python is the ability of an object to take on many forms in different situations

class Parrot:
    def fly(self): # fly is the method having same name in both classes
        print("Parrot can fly")

    def swim(self): # swim is the method having same name in both classes
        print("Parrot can't swim")

class Penguin:
    def fly(self):
        print("Penguin can't fly")

    def swim(self):
        print("Penguin can swim")

def flying_test(bird):
    bird.fly() # this is polymorphism in python

def swimming_test(bird):
    bird.swim() # this is polymorphism in python

parrot = Parrot()
penguin = Penguin()

flying_test(parrot) # this is polymorphism in python
flying_test(penguin) # this is polymorphism in python

swimming_test(parrot)
swimming_test(penguin)
#this is polymorphism in python
