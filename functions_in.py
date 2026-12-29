# functions in python describe everything that can be done in a program

def function_name(parameters): # function definition
    # code
    return parameters # return statement

# calling a function
print(function_name("first program")) # "parameters" is the argument passed to the function

# function with no parameters
def function_name():
    # code
    return "Second program"
print(function_name()) # no arguments passed to the function

# function with no return statement
def function_name():
    # code
    print("Third program")
function_name() # no arguments passed to the function

# function with no return statement and no parameters
def function_name():
    # code
    print("Fourth program")
function_name() # no arguments passed to the function


# function with multiple parameters
def function_name(parameter1, parameter2):
    # code
    return parameter1 + parameter2
print(function_name("first program ", "second program")) # "parameters" is the argument passed to the function 

# function with multiple parameters and no return statement
def function_name(parameter1, parameter2):
    # code
    print(parameter1 + parameter2)
function_name("first program 3 ", "second program 5") # "parameters" is the argument passed to the function 

# loops use cases in functions
def function_name():
    for i in range(10):
        print(i)
function_name()

# loops use cases in functions with parameters
def function_name(parameter):
    for i in range(parameter):
        print(i)
function_name(10)

# loops use cases in functions with multiple parameters
def function_name(parameter1, parameter2):
    for i in range(parameter1):
        print(i)
    for i in range(parameter2):
        print(i)
function_name(10, 20)

from array import array as arr

a = arr('d', [1.1, 3.5, 4.5]) # array of double precision floating point numbers with values 1.1, 3.5, 4.5 and length 3

for i, value in enumerate(a): # enumerate function returns a tuple of index and value of each element in the array
  print(i, value) # prints the index and value of each element in the array
  for i, value in enumerate(a): # enumerate function returns a tuple of index and value of each element in the array
    print(i, value) # prints the index and value of each element in the array


# for-loop with break statement
for i in range(10):
    if i == 5:
        break
    print(i)
# for-loop with continue statement  
for i in range(10):
    if i == 5:
        continue
    print(i)

# for-loop with else statement
for i in range(10):
    print(i)
else:
    print("Loop ended")

# for loop with for loop inside
for i in range(10):
  for j in range(10):
    print(i, j) # prints the index and value of each element in the array
# for loop with for loop inside and break statement
for i in range(10):
  for j in range(10):
    if j == 5:
      break
    print(i, j)

# switch loop python does not have a switch loop
# but we can use if-elif-else statements to achieve the same result

# if-elif-else statements
if 1 == 1:
  print("1 is equal to 1")
elif 1 == 2:
  print("1 is not equal to 2")
else:
  print("1 is not equal to 1 and 2")

