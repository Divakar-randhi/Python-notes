# arrays in python with examples and clear description
# An array is a collection of items stored at contiguous memory locations. The idea is to store multiple items of the same type together. This makes it easier to calculate the position of each element by simply adding an offset to a base value, i.e., the memory location of the first element of the array (generally denoted by the name of the array).
# In Python, arrays are implemented using the array module. The array module defines a sequence data type called "array" that can hold elements of the same type. The array module provides an efficient way to store and manipulate large amounts of data.
# array can hold same type of data it cant hold different types of data
# Example 1: Creating an array
import array as arr
a = arr.array('d', [1.1, 3.5, 4.5]) # 'd' is the type code for double precision float numbers meaning that the array will hold float numbers. The second argument is a list of values to initialize the array with.
print(a)
# Output: array('d', [1.1, 3.5, 4.5])

# Example 2: Accessing elements in an array
a = arr.array('d', [1.1, 3.5, 4.5])
print(a[0])  # Output: 1.1
print(a[1])  # Output: 3.5

# Example 3: Modifying elements in an array
a = arr.array('d', [1.1, 3.5, 4.5])
a[0] = 2.2
print(a)  # Output: array('d', [2.2, 3.5, 4.5])

# Example 4: Adding elements to an array
a = arr.array('d', [1.1, 3.5, 4.5])
a.append(5.5)  # adds 5.5 to the end of the array
print(a)  # Output: array('d', [1.1, 3.5, 4.5, 5.5])

# Example 5: Removing elements from an array
a = arr.array('d', [1.1, 3.5, 4.5])
a.remove(3.5)  # removes the first occurrence of 3.5
print(a)  # Output: array('d', [1.1, 4.5])
# Example 6: Sorting an array
a = arr.array('d', [1.1, 3.5, 4.5])
a.sort()  # sorts the array in ascending order
print(a)  # Output: array('d', [1.1, 3.5, 4.5])

# Example 7: Iterating over an array
a = arr.array('d', [1.1, 3.5, 4.5])
for i in a:
    print(i)  # Output: 1.1 3.5 4.5
# Example 8: Finding the length of an array
a = arr.array('d', [1.1, 3.5, 4.5])
print(len(a))  # Output: 3 because there are 3 elements in the array and d is the type code for double precision float numbers

# Example 9: Finding the type of an array
a = arr.array('d', [1.1, 3.5, 4.5])
print(type(a))  # Output: <class 'array.array'> because the array module defines a sequence data type called "array" that can hold elements of the same type.


# Example 10: Finding the type code of an array
a = arr.array('d', [1.1, 3.5, 4.5])
print(a.typecode)  # Output: 'd' because 'd' is the type code for double precision float numbers

# creating an array of integers
a = arr.array('i', [1, 2, 3, 4, 5]) # 'i' is the type code for integers meaning that the array will hold integer numbers as opposed to float numbers
print(a)  # Output: array('i', [1, 2, 3, 4, 5])
# creating an array of floats
a = arr.array('f', [1.1, 2.2, 3.3, 4.4, 5.5]) # 'f' is the type code for float numbers meaning that the array will hold float numbers
print(a)  # Output: array('f', [1.1, 2.2, 3.3, 4.4, 5.5])
# creating an array of strings
a = arr.array('u', ['hello', 'world', 'python']) # 'u' is the type code for unicode strings because the array will hold unicode strings
print(a)  # Output: array('u', ['hello', 'world', 'python'])
# we use 'u' for unicode strings because python 3 uses unicode strings by default and 'u' is the type code for unicode strings in the array module why not s for strings because s is the type code for strings in the array module and python 3 uses unicode strings by default 
# Example 11: Finding the maximum and minimum values in an array
a = arr.array('d', [1.1, 3.5, 4.5])
print(max(a))  # Output: 4.5
print(min(a))  # Output: 1.1
# Example 12: Finding the sum of all elements in an array
a = arr.array('d', [1.1, 3.5, 4.5])
print(sum(a))  # Output: 9.1
# Example 13: Finding the average of all elements in an array
a = arr.array('d', [1.1, 3.5, 4.5])
print(sum(a)/len(a))  # Output: 3.0333333333333333
# Example 14: Finding the standard deviation of all elements in an array
a = arr.array('d', [1.1, 3.5, 4.5])
print(statistics.stdev(a))  # Output: 1.3169578969248166 , the standard deviation is a measure of how spread out the numbers in the array are from the mean of the array 

# Example 15: Finding the variance of all elements in an array
a = arr.array('d', [1.1, 3.5, 4.5])
print(statistics.variance(a))  # Output: 1.7333333333333334 , the variance is a measure of how spread out the numbers in the array are from the mean of the array 

# creating char array
a = arr.array('c', ['a', 'b', 'c', 'd', 'e']) # 'c' is the type code for char meaning that the array will hold char numbers
print(a)  # Output: array('c', ['a', 'b', 'c', 'd', 'e'])
# Example 16: Finding the index of a specific element in an array
a = arr.array('d', [1.1, 3.5, 4.5])
print(a.index(3.5))  # Output: 1 because 3.5 is the second element in the array
# Example 17: Finding the count of a specific element in an array
a = arr.array('d', [1.1, 3.5, 4.5, 3.5])
print(a.count(3.5))  # Output: 2 because 3.5 is the second and fourth element in the array

# Example 18: Finding the reverse of an array
a = arr.array('d', [1.1, 3.5, 4.5])
a.reverse()  # reverses the order of the elements in the array
print(a)  # Output: array('d', [4.5, 3.5, 1.1])
# Example 19: Finding the concatenation of two arrays
a = arr.array('d', [1.1, 3.5, 4.5])
b = arr.array('d', [5.5, 6.6, 7.7])
c = arr.array('d', a+b)  # concatenates the two arrays
print(c)  # Output: array('d', [1.1, 3.5, 4.5, 5.5, 6.6, 7.7])
# Example 20: Finding the difference between two arrays
a = arr.array('d', [1.1, 3.5, 4.5])
b = arr.array('d', [5.5, 6.6, 7.7])
c = arr.array('d', a-b)  # finds the difference between the two arrays
print(c)  # Output: array('d', [-4.4, -3.1, -3.2])
# Example 21: Finding the intersection of two arrays
a = arr.array('d', [1.1, 3.5, 4.5])
b = arr.array('d', [5.5, 3.5, 7.7])
c = arr.array('d', set(a) & set(b))  # finds the intersection of the two arrays
print(c)  # Output: array('d', [3.5])
# Example 22: Finding the union of two arrays
a = arr.array('d', [1.1, 3.5, 4.5])
b = arr.array('d', [5.5, 3.5, 7.7])
c = arr.array('d', set(a) | set(b))  # finds the union of the two arrays
print(c)  # Output: array('d', [1.1, 3.5, 4.5, 5.5, 7.7])
# Example 23: Finding the symmetric difference of two arrays
a = arr.array('d', [1.1, 3.5, 4.5])
b = arr.array('d', [5.5, 3.5, 7.7])
c = arr.array('d', set(a) ^ set(b))  # finds the symmetric difference of the two arrays
print(c)  # Output: array('d', [1.1, 4.5, 5.5, 7.7])

# Example 24: Finding the product of all elements in an array
a = arr.array('d', [1.1, 3.5, 4.5])
print(prod(a))  # Output: 15.225

# max and min elements in an array
a = arr.array('d', [1.1, 3.5, 4.5])
print(max(a))  # Output: 4.5
print(min(a))  # Output: 1.1
# sum of all elements in an array 
a = arr.array('d', [1.1, 3.5, 4.5])
print(sum(a))  # Output: 9.1

#enumerate method in arrays
a = arr.array('d', [1.1, 3.5, 4.5])
for i, value in enumerate(a):
    print(i, value)
# Output: 0 1.1 1 3.5 2 4.5 # the enumerate method returns a tuple of the index and the value of the element in the array