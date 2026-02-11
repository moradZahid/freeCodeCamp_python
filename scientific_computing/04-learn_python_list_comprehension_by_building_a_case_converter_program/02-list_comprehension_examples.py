iterable = [1, 2, -1, 3, -2]

# Double each element in iterable
spam = []
for i in iterable:
    spam.append(i * 2)
print(spam)

# list comprehension
print([i * 2 for i in iterable])

print(list(map(lambda x: x * 2, iterable)))

# Double only positive element in iterable
spam = []
for i in iterable:
    if i > 0:
        spam.append(i * 2)
print(spam)

# list comprehension
print([i * 2 for i in iterable if i > 0])

print(list(map(lambda x: x * 2, filter(lambda x: x > 0, iterable))))

# If an element is positive double it otherwise square it
spam = []
for i in iterable:
    if i > 0:
        spam.append(i * 2)
    else:
        spam.append(i ** 2)
print(spam)

# list comprhension
print([i * 2 if i > 0 else i ** 2 for i in iterable])

print(list(map(lambda x: x * 2 if x > 0 else x ** 2, iterable)))
