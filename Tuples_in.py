# tuples in python are immutable data type and can be created using () or tuple() function 
# tuples are ordered and indexed

# creating a tuple
t = (1, 2, 3, 4, 5)

# accessing elements in a tuple
print(t[0]) # prints 1

# slicing a tuple
print(t[1:4]) # prints (2, 3, 4)

# concatenating tuples
t1 = (1, 2, 3)
t2 = (4, 5, 6)
t3 = t1 + t2
print(t3) # prints (1, 2, 3, 4, 5, 6)

# creating a tuple with one element
t4 = (1,)
print(t4) # prints (1,)

# creating a tuple with multiple elements
t5 = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(t5) # prints (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
# creating a tuple with multiple elements using tuple() function
t6 = tuple([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print(t6) # prints (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

# creating a tuple with multiple elements using tuple() function and range() function
t7 = tuple(range(1, 11))
print(t7) # prints (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
# creating a tuple with multiple elements using tuple() function and range() function and list comprehension
t8 = tuple([i for i in range(1, 11)])
print(t8) # prints (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

# creating a tuple with multiple elements using tuple() function and range() function and list comprehension and set() function
t9 = tuple(set([i for i in range(1, 11)])) # set() function removes duplicates from a list and returns a set, tuple() function converts a set to a tuple
print(t9) # prints (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

# update tuple using tuple() function and list comprehension and set() function
t10 = tuple(set([i for i in range(1, 11)])) # returns a tuple with unique elements from 1 to 10
t10 = tuple(set([i for i in range(1, 11)]) | set([i for i in range(11, 21)])) # returns a tuple with unique elements from 1 to 20
print(t10) # prints (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20)

# update tuple using tuple() function and list comprehension and set() function and list comprehension and set() function
t11 = tuple(set([i for i in range(1, 11)]) | set([i for i in range(11, 21)]) | set([i for i in range(21, 31)])) # returns a tuple with unique elements from 1 to 30 
print (t11)

# bulit in methods in tuple
# count() method returns the number of times a specified value appears in a tuple
t12 = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(t12.count(1)) # prints 2
# index() method returns the index of the first occurrence of a specified value in a tuple
print(t12.index(1)) # prints 0
# len() method returns the number of elements in a tuple
print(len(t12)) # prints 20
# max() method returns the largest item in a tuple
print(max(t12)) # prints 10
# min() method returns the smallest item in a tuple
print(min(t12)) # prints 1
# tuple() method converts a list into a tuple
print(tuple([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])) # prints (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
# tuple() method converts a string into a tuple 
print(tuple("hello")) # prints ('h', 'e', 'l', 'l', 'o')
# tuple() method converts a set into a tuple
print(tuple(set([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))) # prints (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
# tuple() method converts a range into a tuple
print(tuple(range(1, 11))) # prints (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
# tuple() method converts a dictionary into a tuple
print(tuple({1: 'a', 2: 'b', 3: 'c', 4: 'd', 5: 'e'})) # prints ((1, 'a'), (2, 'b'), (3, 'c'), (4, 'd'), (5, 'e'))

# converting a tuple into a String
t13 = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(str(t13)) # prints (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
type(t13) # prints <class 'tuple'>
# typecode of t13
print(t13.typecode) # prints 'd'

# converting a tuple into a list
t14 = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(list(t14)) # prints [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
type(t14) # prints <class 'tuple'>
# typecode of t14


