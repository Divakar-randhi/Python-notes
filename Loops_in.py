# Loops in python

# for loop

for i in range(1, 11):
    print(i) #prints 1, 2, 3, 4, 5, 6, 7, 8, 9, 10

for i in range(1, 11, 2):
    print(i) #prints 1, 3, 5, 7, 9

for i in range(10, 0, -1):
    print(i) #prints 10, 9, 8, 7, 6, 5, 4, 3, 2, 1

for i in range(1, 11):
    if i % 2 == 0:
        print(i) #prints 2, 4, 6, 8, 10

for i in range(1, 11):
    if i % 2 != 0:
        print(i) #prints 1, 3, 5, 7, 9

# while loop
# example 1 : print numbers from 1 to 10
i = 1
while i <= 10:
    print(i)
    i += 1

# example 2 : print numbers from 10 to 1
i = 10
while i >= 1:
    print(i) # prints 10, 9, 8, 7, 6, 5, 4, 3, 2, 1
    i -= 1

# example 3 : print numbers from 1 to 10 but only print even numbers
i = 1
while i <= 10:
    if i % 2 == 0:
        print(i) # prints 2, 4, 6, 8, 10
    i += 1
# example 4 : print numbers from 1 to 10 but only print odd numbers
i = 1
while i <= 10:
    if i % 2 != 0:
        print(i) # prints 1, 3, 5, 7, 9
    i += 1
# example 5 : print numbers from 1 to 10 but only print numbers that are divisible by 3
i = 1
while i <= 10:
    if i % 3 == 0:
        print(i) # prints 3, 6, 9
    i += 1  


# if else loop
# example 1 : print numbers from 1 to 10 but only print even numbers
i = 1
while i <= 10:
    if i % 2 == 0:
        print(i) # prints 2, 4, 6, 8, 10
    else:
        print("odd number") # prints odd number for 1, 3, 5, 7, 9
    i += 1

# example 2 : print numbers from 1 to 10 but only print odd numbers
i = 1
while i <= 10:
    if i % 2 != 0:
        print(i) # prints 1, 3, 5, 7, 9
    else:
        print("even number") # prints even number for 2, 4, 6, 8, 10  
    i += 1

# match case loop
# example 1 : print numbers from 1 to 10 but only print even numbers
i = 1
while i <= 10:
    match i % 2:
        case 0:
            print(i) # prints 2, 4, 6, 8, 10
        case 1:
            print("odd number") # prints odd number for 1, 3, 5, 7, 9
    i += 1

# termnary statements in the python
# example 1 : print numbers from 1 to 10 but only print even numbers
i = 1
while i <= 10:
    print(i) if i % 2 == 0 else print("odd number") # prints 2, 4, 6, 8, 10
    i += 1

# example 2 : print numbers from 1 to 10 but only print odd numbers
i = 1
while i <= 10:
    print(i) if i % 2 != 0 else print("even number") # prints 1, 3, 5, 7, 9
    i += 1


