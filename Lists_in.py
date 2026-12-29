# Lists in python, explain with examples and clear description
# Lists are used to store multiple items in a single variable.
# Lists are created by placing all the items (elements) inside square brackets [], separated by commas.
# It can have any number of items and they may be of different types (integer, float, string etc.).
# Lists are mutable, meaning, value of elements of a list can be altered.
# Lists are ordered, meaning, the order of elements in the list matters.
# Lists are indexed, meaning, each element in the list has a unique index.

# Example 1: Creating a list
my_list = [1, 2, 3, 4, 5]
print(my_list)

#defined a list with different data types
my_list = [1, "two", 3.0, True, None]
print(my_list)

# Example 2: Accessing elements in a list
print(my_list[0])  # Output: 1
print(my_list[1])  # Output: 2
print(my_list[2])  # Output: 3

# Example 3: Modifying elements in a list
my_list[0] = 10
print(my_list)  # Output: [10, 2, 3, 4, 5]

# Example 4: Adding elements to a list
my_list.append(6) # adds 6 to the end of the list
print(my_list)  # Output: [10, 2, 3, 4, 5, 6]

# Example 5: Removing elements from a list
my_list.remove(2)
print(my_list)  # Output: [10, 3, 4, 5, 6]

# Example 6: Finding the length of a list
print(len(my_list))  # Output: 5

# Example 7: Slicing a list
print(my_list[1:4])  # Output: [3, 4, 5]
print(my_list[:3])  # Output: [10, 3, 4]
print(my_list[3:5])  # Output: [5, 6]
print(my_list[1:])  # Output: [3, 4, 5, 6]
print(my_list[:])  # Output: [10, 3, 4, 5, 6]
print(my_list[::2])  # Output: [10, 4, 6] as it takes every second element from the list starting from index 0

# Example 8: Sorting a list
my_list.sort()
print(my_list)  # Output: [3, 4, 5, 6, 10]

# Example 9: Reversing a list
my_list.reverse()
print(my_list)  # Output: [10, 6, 5, 4, 3]

# Example 10: Concatenating two lists
list1 = [1, 2, 3]
list2 = [4, 5, 6]
list3 = list1 + list2
print(list3)  # Output: [1, 2, 3, 4, 5, 6]

# Example 11: Copying a list
list4 = list1.copy()
print(list4)  # Output: [1, 2, 3]

# Example 12: Checking if an element is in a list
print(2 in list1)  # Output: True
print(7 in list1)  # Output: False

# Example 13: Iterating over a list
for i in my_list:
    print(i) # Output: 10 6 5 4 3

# string to list
my_string = "Hello, World!"
my_list = list(my_string)
print(my_list)  # Output: ['H', 'e', 'l', 'l', 'o', ',', ' ', 'W', 'o', 'r', 'l', 'd', '!']
# list to string
my_list = ['H', 'e', 'l', 'l', 'o', ',', ' ', 'W', 'o', 'r', 'l', 'd', '!']
my_string = ''.join(my_list) # Output: "Hello, World!"
print(my_string)  # Output: "Hello, World!"


# Example 14: Using list comprehension
squares = [x**2 for x in range(10)] # returns the square of numbers from 0 to 9
print(squares)  # Output: [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# Example 15: Using list comprehension with if condition
even_squares = [x**2 for x in range(10) if x % 2 == 0] # returns the square of even numbers from 0 to 9
print(even_squares)  # Output: [0, 4, 16, 36, 64]

# Example 16: Using list comprehension with if-else condition
even_odd_squares = [x**2 if x % 2 == 0 else x**3 for x in range(10)] # returns the square of even numbers and cube of odd numbers from 0 to 9
print(even_odd_squares)  # Output: [0, 1, 4, 27, 16, 125, 36, 343, 64, 729]

# Example 17: Using list comprehension with nested loops
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat_list = [x for row in matrix for x in row] # flattens the matrix into a single list
print(flat_list)  # Output: [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Example 18: Using list comprehension with nested loops and if condition
flat_list = [x for row in matrix for x in row if x % 2 == 0] # returns only even numbers from the matrix
print(flat_list)  # Output: [2, 4, 6, 8]

# Example 19: Using list comprehension with nested loops and if-else condition
flat_list = [x**2 if x % 2 == 0 else x**3 for row in matrix for x in row] # returns the square of even numbers and cube of odd numbers from the matrix
print(flat_list)  # Output: [1, 8, 27, 64, 125, 216, 343, 512, 729]

# Example 20: Using list comprehension with nested loops and if-else condition and list slicing
flat_list = [x**2 if x % 2 == 0 else x**3 for row in matrix for x in row if x > 3]    # returns the square of even numbers and cube of odd numbers from the matrix if the number is greater than 3
print(flat_list)  # Output: [64, 125, 216, 343, 512, 729]

# Example 21: Using list comprehension with nested loops and if-else condition and list slicing and list concatenation
flat_list = [x**2 if x % 2 == 0 else x**3 for row in matrix for x in row if x > 3] + [x for x in range(10)] # returns the square of even numbers and cube of odd numbers from the matrix if the number is greater than 3 and concatenates it with a list of numbers from 0 to 9
print(flat_list)  # Output: [64, 125, 216, 343, 512, 729, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Example 22: Using list comprehension with nested loops and if-else condition and list slicing and list concatenation and list sorting
flat_list = sorted([x**2 if x % 2 == 0 else x**3 for row in matrix for x in row if x > 3] + [x for x in range(10)]) # returns the square of even numbers and cube of odd numbers from the matrix if the number is greater than 3 and concatenates it with a list of numbers from 0 to 9, then sorts the result
print(flat_list)  # Output: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 64, 125, 216, 343, 512, 729]

# Example 23: Using list comprehension with nested loops and if-else condition and list slicing and list concatenation and list sorting and list reversing
flat_list = sorted([x**2 if x % 2 == 0 else x**3 for row in matrix for x in row if x > 3] + [x for x in range(10)], reverse=True) # returns the square of even numbers and cube of odd numbers from the matrix if the number is greater than 3 and concatenates it with a list of numbers from 0 to 9, then sorts the result in descending order
print(flat_list)  # Output: [729, 512, 343, 216, 125, 64, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]


#delete the list
#my_list.clear()
print(my_list)  # Output: []


# list comprehension
# List comprehension is a concise way to create lists in Python. It is a way to apply an expression to each element in a list (or any iterable), and then collect the results into a new list.
# List comprehension is enclosed in square brackets [] and consists of an expression followed by a for clause, and optionally, other for or if clauses.
# The expression can be any valid Python expression, and the for clause iterates over each element in the list (or any iterable).
# The optional if clauses can be used to filter elements based on a condition.
# List comprehension can be used to create new lists, modify existing lists, or perform other operations on lists.
# List comprehension is a powerful feature of Python that can make your code more concise and readable.

# Example 1: Creating a new list with list comprehension
my_list = [x**2 for x in range(10)] # creates a list of squares of numbers from 0 to 9

print(my_list)  # Output: [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# Example 2: Modifying an existing list with list comprehension
my_list = [x for x in range(10)] # creates a list of numbers from 0 to 9
my_list = [x**2 if x % 2 == 0 else x**3 for x in my_list] # modifies the list by squaring even numbers and cubing odd numbers
print(my_list)  # Output: [0, 1, 4, 27, 16, 125, 36, 343, 64, 729]

# Example 3: Filtering elements with list comprehension
my_list = [x for x in range(10) if x % 2 == 0] # creates a list of even numbers from 0 to 9
print(my_list)  # Output: [0, 2, 4, 6, 8]

# list to set conversion
# Example 1: Converting a list to a set using the set() function
my_list = [1, 2, 3, 4, 5, 5, 6, 6, 7, 8, 9, 9]
my_set = set(my_list)
print(my_set)  # Output: {1, 2, 3, 4, 5, 6, 7, 8, 9}

# Example 2: Converting a list to a set using list comprehension
my_list = [1, 2, 3, 4, 5, 5, 6, 6, 7, 8, 9, 9]
my_set = {x for x in my_list}
print(my_set)  # Output: {1, 2, 3, 4, 5, 6, 7, 8, 9}
# Example 3: Converting a list to a set using the set() function and list comprehension
my_list = [1, 2, 3, 4, 5, 5, 6, 6, 7, 8, 9, 9]
my_set = set(x for x in my_list)
print(my_set)  # Output: {1, 2, 3, 4, 5, 6, 7, 8, 9}


#additional methods of list
# Example 1: Using the index() method to find the index of an element in a list
my_list = [1, 2, 3, 4, 5]
print(my_list.index(3))  # Output: 2

# Example 2: Using the count() method to count the number of occurrences of an element in a list
my_list = [1, 2, 3, 4, 5, 5, 6, 6, 7, 8, 9, 9]
print(my_list.count(5))  # Output: 2
# Example 3: Using the sort() method to sort a list in ascending order
my_list = [9, 8, 7, 6, 5, 4, 3, 2, 1]
my_list.sort()
print(my_list)  # Output: [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Example 4: Using the reverse() method to reverse the order of elements in a list
my_list = [1, 2, 3, 4, 5]
my_list.reverse()
print(my_list)  # Output: [5, 4, 3, 2, 1]

# Example 5: Using the extend() method to add elements from another list to the end of a list
my_list = [1, 2, 3]
my_list.extend([4, 5, 6])
print(my_list)  # Output: [1, 2, 3, 4, 5, 6]

# Example 6: Using the insert() method to insert an element at a specific index in a list
my_list = [1, 2, 3, 4, 5]
my_list.insert(2, 6) #inserts 6 at index 2 (the third position) in the list
print(my_list)  # Output: [1, 2, 6, 3, 4, 5]

#pop() method removes the element at the specified position.
# Example 7: Using the pop() method to remove an element from a list
my_list = [1, 2, 3, 4, 5]
my_list.pop(2) #removes the element at index 2 (the third element) from the list
print(my_list)  # Output: [1, 2, 4, 5]

# Example 8: Using the remove() method to remove the first occurrence of an element from a list
my_list = [1, 2, 3, 4, 5, 5, 6, 6, 7, 8, 9, 9]
my_list.remove(5) #removes the first occurrence of 5 from the list
print(my_list)  # Output: [1, 2, 3, 4, 6, 6, 7, 8, 9, 9]

# Example 9: Using the append() method to add an element to the end of a list
my_list = [1, 2, 3, 4, 5]
my_list.append(6) #adds 6 to the end of the list
print(my_list)  # Output: [1, 2, 3, 4, 5, 6]

# Example 10: Using the clear() method to remove all elements from a list
my_list = [1, 2, 3, 4, 5]
#my_list.clear() #removes all elements from the list
print(my_list)  # Output: []

# generator expression
# Example 1: Using a generator expression to create a generator object
my_list = [1, 2, 3, 4, 5]
my_generator = (x**2 for x in my_list) #creates a generator object that generates the square of each element in the list
print(my_generator)  # Output: <generator object <genexpr> at 0x7f8e3c0b8b80> as it returns a generator object, not a list

# sum method of list
# Example 1: Using the sum() method to find the sum of elements in a list
my_list = [1, 2, 3, 4, 5]
print(sum(my_list))  # Output: 15

# Example 2: Using the sum() method to find the sum of elements in a list with a specific condition
my_list = [1, 2, 3, 4, 5]
print(sum(x for x in my_list if x % 2 == 0))  # Output: 6 as it returns the sum of even numbers in the list

# min and max methods of list
# Example 1: Using the min() method to find the minimum element in a list
my_list = [1, 2, 3, 4, 5]
print(min(my_list))  # Output: 1

# Example 2: Using the max() method to find the maximum element in a list
my_list = [1, 2, 3, 4, 5]
print(max(my_list))  # Output: 5

#any method of list
# Example 1: Using the any() method to check if any element in a list is True
my_list = [0, 0, 0, 1, 0]
print(any(my_list))  # Output: True as it returns True if any element in the list is True as 1 is considered True in Python

#all method of list
# Example 1: Using the all() method to check if all elements in a list are True
my_list = [1, 2, 3, 4, 5]
print(all(my_list))  # Output: True as it returns True if all elements in the list are True as all elements are non-zero and non-empty in Python

#range in list
# Example 1: Using the range() function to generate a list of numbers
my_list = list(range(1, 6)) #creates a list of numbers from 1 to 5
print(my_list)  # Output: [1, 2, 3, 4, 5]

# Example 2: Using the range() function to generate a list of numbers with a specific step
my_list = list(range(1, 11, 2)) #creates a list of odd numbers from 1 to 9
print(my_list)  # Output: [1, 3, 5, 7, 9]

# Example 3: Using the range() function to generate a list of numbers in reverse order
my_list = list(range(10, 0, -1)) #creates a list of numbers from 10 to 1 in reverse order
print(my_list)  # Output: [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]

# Example 4: Using the range() function to generate a list of numbers with a specific step in reverse order
my_list = list(range(10, 0, -2)) #creates a list of even numbers from 10 to 2 in reverse order
print(my_list)  # Output: [10, 8, 6, 4, 2]

# Example 5: Using the range() function to generate a list of numbers with a specific step in reverse order
my_list = list(range(10, 0, -3)) #creates a list of numbers from 10 to 1 in reverse order with a step of 3
print(my_list)  # Output: [10, 7, 4, 1]