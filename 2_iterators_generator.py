'''
1. Iterator : An iterator is an object that allows you to traverse through 
 all the elements of a collection, one by one using next()
 such as a list or a tuple, one at a time. It provides a way to access the e
 elements of a collection without exposing the underlying structure.

'''

numbers = [10, 20, 30]

# Convert list into iterator

iterator = iter(numbers)

# Fetch values one at a time

print(next(iterator))
print(next(iterator))
print(next(iterator))

# 2. GENERATOR FUNCTIONS
'''
Generator: Special iterator that uses yieldto generate values one by one
also supports lazy evaluation, meaning it generates values on-the-fly as needed,
which can save memory when working with large datasets.

'''

def even_numbers():

    yield 2
    yield 4
    yield 6


gen = even_numbers()

print(next(gen))
print(next(gen))
print(next(gen))


# 3. yield from

# yield from is used to combine generators

def generator1():

    yield 1
    yield 2


def generator2():

    yield from generator1()

    yield 3
    yield 4


gen2 = generator2()

for value in gen2:

    print(value)

# 4. GENERATOR EXPRESSION : 

# Similar to list comprehension (use parentheses instead of square brackets)
# but memory efficient

squares = (
    x * 2 for x in range(10)
)

for value in squares:

    print(value)


# 5. LAZY EVALUATION

# List comprehension stores ALL values
# in memory immediately

numbers_list = [
    x for x in range(1000000)
]

# Generator expression creates values
# one-by-one only when needed

numbers_generator = (
    x for x in range(1000000)
)

print(numbers_generator)

# Generators save memory because values are generated lazily


# =========================================
# 6. itertools.chain
# =========================================

# chain combines multiple iterables

from itertools import chain

a = [1, 2]
b = [3, 4]

combined = chain(a, b)

for item in combined:

    print(item)


# 7. itertools.islice

# islice slices iterator data

from itertools import islice

numbers = iter(range(20))

slice_data = islice(numbers, 5)

for item in slice_data:

    print(item)


# 8. itertools.groupby

# groupby groups similar values together

from itertools import groupby

data = [1, 1, 2, 2, 3, 3]

grouped = groupby(data)

for key, group in grouped:

    print(key, list(group))


# 9. itertools.product

# product creates cartesian product

from itertools import product

colors = ["Red", "Blue"]

sizes = ["S", "M"]

result = product(colors, sizes)

for item in result:

    print(item)