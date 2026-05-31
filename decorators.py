
"""
DECORATORS IN PYTHON

Topics:
1. Basic Decorator
2. Decorator with Arguments
3. Stacking Decorators
4. Timer Decorator
5. Retry Decorator
6. functools.lru_cache
7. functools.cached_property
8. Class Decorator
"""

import functools
import time


# ----------------------------------------------------
# 1. BASIC DECORATOR
# ----------------------------------------------------

def decorator(func):
    def wrapper():
        return f"Before | {func()} | After"
    return wrapper


@decorator
def hello():
    return "Hello World"


# ----------------------------------------------------
# 2. DECORATOR WITH ARGUMENTS
# ----------------------------------------------------

def repeat(n):
    def decorator(func):
        def wrapper():
            result = []
            for _ in range(n):
                result.append(func())
            return result
        return wrapper
    return decorator


@repeat(3)
def greet():
    return "Hi!"


# ----------------------------------------------------
# 3. STACKING DECORATORS
# ----------------------------------------------------

def bold(func):
    def wrapper():
        return "<b>" + func() + "</b>"
    return wrapper


def italic(func):
    def wrapper():
        return "<i>" + func() + "</i>"
    return wrapper


@bold
@italic
def text():
    return "Hello"


# ----------------------------------------------------
# 4. TIMER DECORATOR
# ----------------------------------------------------

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()

        return {
            "result": result,
            "time_taken": end - start
        }

    return wrapper


@timer
def add(a, b):
    return a + b


# ----------------------------------------------------
# 5. RETRY DECORATOR
# ----------------------------------------------------

def retry(times=3):
    def decorator(func):
        def wrapper(*args, **kwargs):

            last_error = None

            for _ in range(times):
                try:
                    return func(*args, **kwargs)

                except Exception as e:
                    last_error = e

            return str(last_error)

        return wrapper

    return decorator


# ----------------------------------------------------
# 6. LRU CACHE
# ----------------------------------------------------

@functools.lru_cache(maxsize=None)
def fib(n):

    if n < 2:
        return n

    return fib(n - 1) + fib(n - 2)


# ----------------------------------------------------
# 7. CACHED PROPERTY
# ----------------------------------------------------

class Data:

    def __init__(self, value):
        self.value = value

    @functools.cached_property
    def expensive(self):
        return self.value ** 2


# ----------------------------------------------------
# 8. CLASS DECORATOR
# ----------------------------------------------------

def add_repr(cls):

    def __repr__(self):
        return f"{cls.__name__}({self.__dict__})"

    cls.__repr__ = __repr__

    return cls


@add_repr
class User:

    def __init__(self, name, age):
        self.name = name
        self.age = age