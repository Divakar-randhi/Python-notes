# Dicationaries in python explain with detailed explaination and clear understanding with examples

# Dictionaries are used to store data values in key:value pairs.
# A dictionary is a collection which is unordered, changeable and indexed.
# In Python dictionaries are written with curly brackets, and they have keys and values.

# Creating a Dictionary:
# A dictionary is created by placing a comma-separated sequence of key:value pairs within curly braces {}.

# Syntax
# dict = { key1 : value1, key2 : value2, key3 : value3 }

# Example
# Create a Dictionary:
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

# Accessing Items
# You can access the items of a dictionary by referring to its key name, inside square brackets:

# Example
# Get the value of the "model" key:
x = thisdict["model"]
print(x) # prints Mustang

# There is also a method called get() that will give you the same result:

# Example
# Get the value of the "model" key:
x = thisdict.get("model")
print(x) # prints Mustang

# Change Values
# You can change the value of a specific item by referring to its key name:

# Example
# Change the "year" to 2018:
thisdict["year"] = 2018
print(thisdict) # prints {'brand': 'Ford', 'model': 'Mustang', 'year': 2018}
# Note: You can update one key at a time. You cannot update multiple keys at once.
# Note: Dictionaries are unordered, so the items will appear in a different order each time you use them.
# Note: You cannot access items in a dictionary by referring to an index or a key name. You can only access the values by referring to its key name.
# Note: If you need to add new items to the dictionary, you can use the update() method.
# Note: If you need to remove an item, you can use the pop() method.
# Note: If you want to clear the entire dictionary, use the clear() method.
# Note: You can use the len() function to get the number of items in a dictionary.
# Note: You can use the keys() function to return a list of all the keys in the dictionary.
# Note: You can use the values() function to return a list of all the values in the dictionary.
# Note: You can use the items() function to return a list containing a tuple for each key value pair.
# Note: You can use the copy() function to make a copy of a dictionary.
# Note: You can use the sorted() function to sort a dictionary by value.
# Note: You can use the sorted() function to sort a dictionary by key.
# Note: You can use the set() function to remove duplicate values from a dictionary.
# Note: You can use the fromkeys() function to create a new dictionary with keys from a list and values set to a specified value.
# Note: You can use the popitem() function to remove the last item from a dictionary.
# Note: You can use the update() function to update the value of a specific item.
# Note: You can use the setdefault() function to set a default value for a key that does not exist.
# Note: You can use the items() function to return a list containing a tuple for each key value pair.

# methods in dictionaries
# clear()	Removes all the elements from the dictionary
# example 
# thisdict = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }
# thisdict.clear()
# print(thisdict) # prints {}

#copy()	Returns a copy of the dictionary
# example
thisdict = {  
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
mydict = thisdict.copy()
print(mydict) # prints {'brand': 'Ford', 'model': 'Mustang', 'year': 1964}

# fromkeys()	Returns a dictionary with the specified keys and value
# example
keys = ['brand', 'model', 'year']
values = ['Ford', 'Mustang', 1964]
mydict = dict.fromkeys(keys, values) # prints {'brand': ['Ford', 'Mustang', 1964], 'model': ['Ford', 'Mustang', 1964], 'year': ['Ford', 'Mustang', 1964]}
print(mydict)
# get()	Returns the value of the specified key. If the key does not exist: returns None
# example
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
x = thisdict.get("model")
print(x) # prints Mustang

# items()	Returns a list containing a tuple for each key value pair
# example
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
x = thisdict.items()
print(x) # prints dict_items([('brand', 'Ford'), ('model', 'Mustang'), ('year', 1964)])

# keys()	Returns a list of all the keys in the dictionary
# example
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
x = thisdict.keys()
print(x) # prints dict_keys(['brand', 'model', 'year'])

# pop()	Removes the element with the specified key
# example
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict.pop("model")
print(thisdict) # prints {'brand': 'Ford', 'year': 1964}

# popitem()	Removes the last inserted key-value pair
# example
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict.popitem()
print(thisdict) # prints {'brand': 'Ford', 'model': 'Mustang'}

# setdefault()	Returns the value of the specified key. If the key does not exist: insert the key, with the specified value
# example
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
x = thisdict.setdefault("model", "Bronco")
print(x) # prints Mustang
# update()	Updates the dictionary with the specified key-value pairs
# example
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict.update({"year": 2020, "color": "red"})
print(thisdict) # prints {'brand': 'Ford', 'model': 'Mustang', 'year': 2020, 'color': 'red'}

# values()	Returns a list of all the values in the dictionary
# example
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
x = thisdict.values()
print(x) # prints dict_values(['Ford', 'Mustang', 1964])

# Note: You can use the sorted() function to sort a dictionary by value.
# example
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
x = sorted(thisdict.values())
print(x) # prints [1964, 'Ford', 'Mustang']

# operations in Dictionarires
# Note: You can use the in operator to check if a key exists in the dictionary.
# example
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
if "model" in thisdict:
  print("Yes, 'model' is one of the keys in the thisdict dictionary")
# Note: You can use the len() function to get the number of items in a dictionary.
# example
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
x = len(thisdict)