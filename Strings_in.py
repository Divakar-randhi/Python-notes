# Strings in Python
# Strings are immutable
# Strings are sequences of characters

# Eamples with clear detailed explainations

# for example
Di = "divakar"
print(Di[0])
print(Di[1])
print(Di[2])

# for example
Di = "divakar"
print(Di[0:3]) # prints div
print(Di[0:5]) # prints divak

# for example
Di = "divakar"
print(Di[0:5:2]) # prints dk because 2 is the step value which means it will print every second character

# for example
Di = "divakar"
print(Di[::-1]) # prints rakavid because -1 is the step value which means it will print every second character in reverse order
print(reversed(Di)) # prints rakavid because reversed is a built in function which reverses the string

# methods in strings
# for example 
Di = "divakar"
print(Di.upper()) # prints DIVAKAR
print(Di.lower()) # prints divakar
print(Di.capitalize()) # prints Divakar
print(Di.title()) # prints Divakar
print(Di.isupper()) # prints False
print(Di.islower()) # prints True
print(Di.isalpha()) # prints True because all characters are alphabets
print(Di.isalnum()) # prints True because all characters are alphanumeric
print(Di.isdigit()) # prints False because all characters are not digits
print(Di.isdecimal()) # prints False because all characters are not decimal
print(Di.isidentifier()) # prints False because all characters are not identifier, identifier means it can be used as a variable name
print(Di.isprintable()) # prints True because all characters are printable
print(Di.isspace()) # prints False because all characters are not space
print(Di.startswith("d")) # prints True because the string starts with d
print(Di.endswith("r")) # prints True because the string ends with r
print(Di.find("a")) # prints 2 because the first occurrence of a is at index 2
print(Di.rfind("a")) # prints 5 because the last occurrence of a is at index 5
print(Di.count("a")) # prints 2 because the character a occurs 2 times in the string
print(Di.replace("a", "o")) # prints divokar because all occurrences of a are replaced with o
print(Di.split("a")) # prints ['div', 'k', 'r'] because the string is split at every occurrence of a
print(Di.join(["d", "i", "v", "a", "k", "a", "r"])) # prints divakar because the list is joined with the string 
print(Di.strip()) # prints divakar because the leading and trailing spaces are removed
print(Di.lstrip()) # prints divakar because the leading spaces are removed
print(Di.rstrip()) # prints divakar because the trailing spaces are removed
print(Di.center(10, "*")) # prints ***divakar*** because the string is centered with * and the total length is 10
print(Di.ljust(10, "*")) # prints divakar*** because the string is left justified with * and the total length is 10
print(Di.rjust(10, "*")) # prints ***divakar because the string is right justified with * and the total length is 10
print(Di.format("divakar")) # prints divakar because the string is formatted with the given argument
print(Di.format("divakar", "kumar")) # prints divakar kumar because the string is formatted with the given arguments
print(Di.format("divakar", "kumar", "singh")) # prints divakar kumar singh because the string is formatted with the given arguments

# for loop in strings
# for example
Di = "divakar"
for i in Di:
    print(i)
# prints each character of the string
# for example
Di = "divakar"
for i in Di:
    print(i, end=" ")