
# 1. BASIC DECORATOR

# Decorator:
# Function that takes another function,
# adds extra behavior, and returns a new function

def decorator(func):

    def wrapper():
        print("Before function runs")
        func()
        print("After function runs")

    return wrapper


@decorator
def hello():
    print("Hello World")


hello()


# 2. DECORATOR WITH ARGUMENTS

# Used when decorator needs parameters

def repeat(n):

    def decorator(func):

        def wrapper():

            for i in range(n):
                print(f"Run {i+1}")
                func()

        return wrapper

    return decorator


@repeat(3)
def greet():
    print("Hi!")

greet()


# 3. STACKING DECORATORS

# Multiple decorators applied one after another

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


print(text())


# 4. TIMER DECORATOR (REAL USE CASE)

import time

def timer(func):

    def wrapper(*args, **kwargs):

        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()

        print("Time taken:", end - start)

        return result

    return wrapper


@timer
def work():
    time.sleep(1)
    print("Work done")

work()


# 5. RETRY DECORATOR (IMPORTANT IN REAL SYSTEMS)

import time
import random

def retry(times=3):

    def decorator(func):

        def wrapper(*args, **kwargs):

            for attempt in range(times):

                try:
                    return func(*args, **kwargs)

                except Exception as e:
                    print(f"Attempt {attempt+1} failed:", e)
                    time.sleep(1)

            print("All retries failed")

        return wrapper

    return decorator


@retry(times=3)
def unstable():
    if random.random() < 0.7:
        raise ValueError("Random Error")
    return "Success"


print(unstable())


# 6. functools.lru_cache

import functools

# Caches function results to avoid recomputation

@functools.lru_cache(maxsize=None)
def fib(n):

    if n < 2:
        return n

    return fib(n-1) + fib(n-2)


print(fib(10))


# 7. cached_property (CLASS LEVEL CACHE)

import functools
import time

class Data:

    def __init__(self, value):
        self.value = value

    @functools.cached_property
    def expensive(self):

        print("Computing...")

        time.sleep(2)

        return self.value ** 2


obj = Data(5)

print(obj.expensive)  # computed
print(obj.expensive)  # cached (fast)


# 8. CLASS DECORATOR

# Decorator applied to a class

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


u = User("Ritika", 22)

print(u)