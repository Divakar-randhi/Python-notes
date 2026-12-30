#type casting in python

x = 1
y = 2.8
#z = 1j # complex number
a = "hello"
b = True
c = 123.0 #float number
print(type(x))
print(type(y))
print(type(a))
print(type(b))
print(type(c))

#convert int to float
a = float(x)
print(a)
print(type(a))

#convert float to int
b = int(y)
print(b)
print(type(b))

#convert int to complex
c = complex(x)
print(c)
print(type(c))

#convert complex to int

#d = int(c)
#print(d)
#print(type(d))

# print months in a year 
months = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]
for month in months:
    print(month)
# print months in a year using while loop
i = 0
while i < len(months):
    print(months[i])
    i += 1

# print mmonths dyanamacally
for month in range(1, 13):
    print(months[month-1])

# print mmonths dyanamacally using getting data as dyanamacally not from months pre-defined list
for month in range(1, int(input("enter the number of months: ")) + 1):
    print(months[month-1])
# print mmonths dyanamacally using getting data as dyanamacally not from months pre-defined list