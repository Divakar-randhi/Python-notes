# to store variables in python we use data types like int, float, str, bool, list, tuple, set, dict etc.

# int
x = 10
print(type(x))

# float
y = 10.5
print(type(y))

# str
z = "hello"
print(type(z))

# bool
a = True
print(type(a))

# list
b = [1, 2, 3, 4, 5]
print(type(b))

# tuple
c = (1, 2, 3, 4, 5)
print(type(c))

# set
d = {1, 2, 3, 4, 5}
print(type(d))

# dict
e = {"name": "John", "age": 30, "city": "New York"}
print(type(e))
print(e["name"])
# print(e["age"])
# print(e["city"])

# print(e.keys()) 
# print(e.values())
# print(e.items())
# print(e.get("name"))
# print(e.get("age"))
# print(e.get("city"))
# print(e.get("gender"))
# print(e.get("gender", "Not Found"))

#Type casting
x = 10
print(type(x))
x = str(x)
print(type(x))
x = int(x)
print(type(x))
x = float(x)
print(type(x))
x = bool(x)
print(type(x))

# Data type conversion
x = 10
print(type(x))
x = str(x)
print(type(x))
x = int(x)
print(type(x))

# data structures in python
# list, tuple, set, dict

# list
f = [1, 2, 3, 4, 5]
print(type(f))
print(f[0])
print(f[1])
print(f[2])
print(f[3])
print(f[4])
f[0] = 10
print(f)

# methods of list
f.append(6) # adds an element to the end of the list
print(f)
f.insert(0, 0) # inserts an element at a specific index
print(f)
f.remove(0) # removes an element from the list
print(f)
f.pop(0) # removes an element from the end of the list
print(f)
f.clear() # removes all elements from the list
print(f)
f = [1, 2, 3, 4, 5]
print(f.count(1)) # counts the number of occurrences of an element in the list
print(f.index(2)) # returns the index of an element in the list
f.reverse() # reverses the order of the elements in the list
print(f)
f.sort() # sorts the elements in the list
print(f)
f = [6,1, 2, 3, 4, 5]

# tuple
g = (1, 2, 3, 4, 5)
print(type(g))
print(g[0])
print(g[1])
print(g[2])
print(g[3])
print(g[4])
#g[0] = 10 # tuples are immutable, so we cannot change the value of an element in the tuple
print(g)
# methods of tuple
# tuple does not have any methods, because it is immutable
# set
h = {1, 2, 3, 4, 5}
print(type(h))
print(h)
# methods of set
h.add(6) # adds an element to the set
print(h)
h.remove(1) # removes an element from the set
print(h)
h.pop() # removes an element from the set
print(h)
h.clear() # removes all elements from the set
print(h)
h = {1, 2, 3, 4, 5}
print(h.difference({2, 3, 4})) # returns the difference between two sets
print(h.intersection({2, 3, 4})) # returns the intersection of two sets
print(h.union({2, 3, 4})) # returns the union of two sets
print(h.symmetric_difference({2, 3, 4})) # returns the symmetric difference of two sets
print(h.isdisjoint({2, 3, 4})) # returns True if two sets have no elements in common
print(h.issubset({1, 2, 3, 4, 5})) # returns True if one set is a subset of another set
print(h.issuperset({1, 2, 3, 4, 5})) # returns True if one set is a superset of another set
#print(h.copy()) # returns a copy of the set
y=h.copy()
print(y)
# dict
i = {"name": "John", "age": 30, "city": "New York"}
print(type(i))
print(i)
# methods of dict
i.update({"name": "Jane", "age": 25, "city": "Los Angeles"}) # updates the value of a key
print(i)
i.pop("name") # removes a key-value pair from the dictionary
print(i)
i.clear() # removes all key-value pairs from the dictionary
print(i)
i = {"name": "John", "age": 30, "city": "New York"}
print(i.keys()) # returns a list of all keys in the dictionary
print(i.values()) # returns a list of all values in the dictionary
print(i.items()) # returns a list of all key-value pairs in the dictionary
print(i.get("name")) # returns the value of a key
print(i.get("age"))
print(i.get("city"))
print(i.get("gender"))
print(i.get("gender", "Not Found"))
# print(i["gender"]) # returns the value of a key, if the key does not exist, it will raise an error
# print(i["gender", "Not Found"]) # returns the value of a key, if the key does not exist, it will raise an error

# functions in python
# def function_name(parameters):
#     # code to be executed
#     return value

def add(a, b):
    return a + b

print(add(1, 2))

# loops in python
# for loop
for i in range(1, 11):
    print(i)

# while loop
i = 1
while i <= 10:
    print(i)
    i += 1  
# break statement
for i in range(1, 11):
    if i == 5:
        break
    print(i)
# continue statement
for i in range(1, 11):
    if i == 5:
        continue #continue statement is used to skip the current iteration of a loop and move on to the next iteration. When the continue statement is executed, the rest of the code inside the loop for that iteration is skipped, and the loop proceeds to the next iteration.
    print(i)
# pass statement
for i in range(1, 11):
    if i == 5: #pass statement is used as a placeholder for future code. When the pass statement is executed, nothing happens, but you avoid getting an error when empty code is not allowed.
        pass
    print(i)
# else statement
for i in range(1, 11):
    print(i)
else:
    print("Loop is over")

# try except statement
try:
    print(10 / 0)
except ZeroDivisionError:
    print("Cannot divide by zero")
# finally statement
try:
    print(10 / 0)
except ZeroDivisionError:
    print("Cannot divide by zero")
finally:
    print("This will always be executed")

# classes in python
class MyClass:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")
# creating an object of the class
obj = MyClass("John", 30)
obj.introduce()
# inheritance in python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return "Woof!"
class Cat(Animal):
    def speak(self):
        return "Meow!"
# creating objects of the class
dog = Dog("Buddy")
cat = Cat("Whiskers")
print(dog.speak())
print(cat.speak())
# modules in python
 import math
 print(math.sqrt(16))
# from math import sqrt
 print(sqrt(16))


 #class methods and static methods
class MyClass:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")

    @classmethod
    def from_string(cls, string):
        name, age = string.split(",")
        return cls(name, int(age))

    @staticmethod
    def is_adult(age):
        return age >= 18
# creating an object of the class
obj = MyClass("John", 30)
obj.introduce()
# creating an object of the class using the class method
obj2 = MyClass.from_string("Jane,25")
obj2.introduce()
# calling the static method
print(MyClass.is_adult(20))
# decorators in python
def my_decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello()
# generators in python
def my_generator():
    yield 1
    yield 2
    yield 3

gen = my_generator()
print(next(gen))
print(next(gen))
print(next(gen))
# context managers in python
with open("file.txt", "r") as f:
    print(f.read())
# f.close() # context managers automatically close the file when the block of code is exited
# f = open("file.txt", "r")
# try:
#     print(f.read())
# finally:
#     f.close() # context managers automatically close the file when the block of code is exited

# math calculations
import math
print(math.sqrt(16))
# print(math.sqrt(-16)) # math domain error
# print(math.sqrt("16")) # type error
# print(math.sqrt(16, 2)) # too many arguments
# print(math.sqrt()) # not enough arguments

# search a number given list of numbers

def search(numbers, target):
    for i in numbers:
        if i == target:
            return True
    return False

numbers = [1, 2, 3, 4, 5]
target = 3
print(search(numbers, target))