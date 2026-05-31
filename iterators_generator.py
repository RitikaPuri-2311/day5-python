"""
ITERATORS & GENERATORS

Topics:
1. iter() and next()
2. Generator Functions (yield)
3. yield from
4. Generator Expressions
5. Lazy Evaluation
6. itertools.chain
7. itertools.islice
8. itertools.groupby
9. itertools.product
"""

from itertools import chain, islice, groupby, product


# ----------------------------------------------------
# ITERATOR
# ----------------------------------------------------

def get_iterator_values():
    """Convert list into iterator and return values."""
    numbers = [10, 20, 30]

    iterator = iter(numbers)

    return [
        next(iterator),
        next(iterator),
        next(iterator)
    ]


# ----------------------------------------------------
# GENERATOR FUNCTION
# ----------------------------------------------------

def even_numbers():
    """Generate even numbers using yield."""
    yield 2
    yield 4
    yield 6


# ----------------------------------------------------
# YIELD FROM
# ----------------------------------------------------

def generator1():
    yield 1
    yield 2


def generator2():
    yield from generator1()
    yield 3
    yield 4


# ----------------------------------------------------
# GENERATOR EXPRESSION
# ----------------------------------------------------

def double_numbers():
    """Return generator expression."""
    return (x * 2 for x in range(10))


# ----------------------------------------------------
# LAZY EVALUATION
# ----------------------------------------------------

def lazy_generator():
    """Return large generator."""
    return (x for x in range(1000000))


# ----------------------------------------------------
# ITERTOOLS.CHAIN
# ----------------------------------------------------

def combine_lists():
    a = [1, 2]
    b = [3, 4]

    return list(chain(a, b))


# ----------------------------------------------------
# ITERTOOLS.ISLICE
# ----------------------------------------------------

def slice_iterator():
    numbers = iter(range(20))

    return list(islice(numbers, 5))


# ----------------------------------------------------
# ITERTOOLS.GROUPBY
# ----------------------------------------------------

def group_numbers():
    data = [1, 1, 2, 2, 3, 3]

    result = {}

    for key, group in groupby(data):
        result[key] = list(group)

    return result


# ----------------------------------------------------
# ITERTOOLS.PRODUCT
# ----------------------------------------------------

def color_size_product():
    colors = ["Red", "Blue"]
    sizes = ["S", "M"]

    return list(product(colors, sizes))