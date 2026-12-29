# sets in pythons explain with detailed explanation

# sets are unordered collection of unique elements
# sets are mutable
# sets are written with curly brackets
# sets are used to remove duplicate elements from a list
# sets are used to perform mathematical set operations such as union, intersection, difference, symmetric difference
# sets are used to store multiple items in a single variable
# sets real time examples are used in data structures such as graphs, trees, hash tables, etc.
# sets are used to store multiple items in a single variable

#example of sets
my_set = {1, 2, 3, 4, 5}
print(my_set)

# example of sets with duplicate elements
my_set = {1, 2, 3, 4, 5, 1, 2, 3, 4, 5}
print(my_set)

# example of sets with different data types
my_set = {1, "divakar", 3.14, True}
print(my_set)

# example of sets with different data types and duplicate elements
my_set = {1, "divakar", 3.14, True, 1, "divakar", 3.14, True}
print(my_set)

# example of sets with different data types and duplicate elements and different order
my_set = {1, "divakar", 3.14, True, 1, "divakar", 3.14, True}
print(my_set)
# example of sets with different data types and duplicate elements and different order and different data types
my_set = {1, "divakar", 3.14, True, 1, "divakar", 3.14, True, 1, "divakar", 3.14, True}
print(my_set)
# example of sets with different data types and duplicate elements and different order and different data types and different order
my_set = {1, "divakar", 3.14, True, 1, "divakar", 3.14, True, 1, "divakar", 3.14, True, 1, "divakar", 3.14, True}
print(my_set)

# example of sets with different data types and duplicate elements and different order and different data types and different order and different data types
my_set = {1, "divakar", 3.14, True, 1, "divakar", 3.14, True, 1, "divakar", 3.14, True, 1, "divakar", 3.14, True, 1, "divakar", 3.14, True}
print(my_set)

# methods of sets
# add() - adds an element to the set
# clear() - removes all elements from the set
# copy() - returns a copy of the set
# difference() - returns the difference of two or more sets as a new set
# difference_update() - removes all elements of another set from this set
# discard() - removes an element from the set if it is a member. If the element is not a member, do nothing.
# intersection() - returns the intersection of two sets as a new set
# intersection_update() - updates the set with the intersection of itself and another
# isdisjoint() - returns True if two sets have a null intersection
# issubset() - returns True if another set contains this set
# issuperset() - returns True if this set contains another set
# pop() - removes and returns an arbitrary set element. Raises KeyError if the set is empty.
# remove() - removes an element from the set. If the element is not a member, raises a KeyError.
# symmetric_difference() - returns the symmetric difference of two sets as a new set
# symmetric_difference_update() - updates a set with the symmetric difference of itself and another
# union() - returns the union of sets as a new set
# update() - updates a set with the union of itself and others
# example of sets methods
my_set = {1, 2, 3, 4, 5}
my_set.add(6)
print(my_set) # Prints {1, 2, 3, 4, 5, 6}
my_set.clear() # prints {}
print(my_set)

# example of sets methods
my_set = {1, 2, 3, 4, 5}
my_set.add(6)
print(my_set) # Prints {1, 2, 3, 4, 5, 6}
#copy method
my_set_copy = my_set.copy()
print(my_set_copy) # Prints {1, 2, 3, 4, 5, 6}
#difference method
my_set_difference = my_set.difference({1, 2, 3})
print(my_set_difference) # Prints {4, 5, 6}
#difference_update method
my_set_difference_update = my_set.difference_update({1, 2, 3})
print(my_set_difference_update) # Prints {4, 5, 6}
#discard method
my_set_discard = my_set.discard(4)
print(my_set_discard) # Prints {5, 6}
#intersection method
my_set_intersection = my_set.intersection({1, 2, 3})
print(my_set_intersection) # Prints {1, 2, 3}
#intersection_update method
my_set_intersection_update = my_set.intersection_update({1, 2, 3})
print(my_set_intersection_update) # Prints {1, 2, 3}
#isdisjoint method
my_set_isdisjoint = my_set.isdisjoint({4, 5, 6})
print(my_set_isdisjoint) # Prints True
#issubset method
my_set_issubset = my_set.issubset({1, 2, 3, 4, 5, 6})
print(my_set_issubset) # Prints True
#issuperset method
my_set_issuperset = my_set.issuperset({1, 2, 3})
print(my_set_issuperset) # Prints True
#pop method
my_set_pop = my_set.pop()
print(my_set_pop) # Prints 5
#remove method
my_set_remove = my_set.remove(6)
print(my_set_remove) # Prints {1, 2, 3}
#symmetric_difference method
my_set_symmetric_difference = my_set.symmetric_difference({1, 2, 3})
print(my_set_symmetric_difference) # Prints {4, 5, 6}
#symmetric_difference_update method
my_set_symmetric_difference_update = my_set.symmetric_difference_update({1, 2, 3})
print(my_set_symmetric_difference_update) # Prints {4, 5, 6}
#union method
my_set_union = my_set.union({1, 2, 3})
print(my_set_union) # Prints {1, 2, 3, 4, 5, 6}
#update method
my_set_update = my_set.update({1, 2, 3})
print(my_set_update) # Prints {1, 2, 3, 4, 5, 6}

# operations with sets 
# union of sets
my_set = {1, 2, 3, 4, 5}
my_set2 = {4, 5, 6, 7, 8}
my_set_union = my_set.union(my_set2)
print(my_set_union) # Prints {1, 2, 3, 4, 5, 6, 7, 8}
# intersection of sets
my_set = {1, 2, 3, 4, 5}
my_set2 = {4, 5, 6, 7, 8}
my_set_intersection = my_set.intersection(my_set2)
print(my_set_intersection) # Prints {4, 5}
# difference of sets
my_set = {1, 2, 3, 4, 5}
my_set2 = {4, 5, 6, 7, 8}
my_set_difference = my_set.difference(my_set2)
print(my_set_difference) # Prints {1, 2, 3}
# symmetric difference of sets
my_set = {1, 2, 3, 4, 5}
my_set2 = {4, 5, 6, 7, 8}
my_set_symmetric_difference = my_set.symmetric_difference(my_set2)
print(my_set_symmetric_difference) # Prints {1, 2, 3, 6, 7, 8}
# issubset method
my_set = {1, 2, 3, 4, 5}  
my_set2 = {1, 2, 3, 4, 5, 6}
print(my_set.issubset(my_set2)) # Prints True

