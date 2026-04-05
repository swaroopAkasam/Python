'''
1. What is a Decorator?
A Decorator is a function which modified another function without changing its code.
Think of it like wrapping a gift:
    The gift = your original function
    The wrapper = decorator
    The gift stays the same, but its behavior is enhanced

2. Why do we use decorators?
Decorators are used to:
    Add logging
    Measure execution time
    Check permissions/authentication
    Cache results
    Validate inputs
In short: add functionality without touching original code
'''

'''
3. Functions are First-Class Objects
In Python, functions can:
    Be assigned to variables
    Be passed as arguments
    Be returned from other functions
'''
def greet():
    print("hello")
say_hello = greet
say_hello() # hello
print()

# 4. Basic Decorator Structure
# A decorator is just a function that takes another function as input:
def my_decorator(func):
    def wrapper():
        print("Before func runs")
        func()
        print("After func runs")
    return wrapper

# 5. Using a Decorator (Manual Way)
def say_hello():
    print("Hello!")
decorated = my_decorator(say_hello)
decorated()
print()

'''
o/p:
Before function runs
Hello!
After function runs
'''

# 6. Using @ Syntax (Pythonic Way)
@my_decorator
def say_hello():
    print("Hello!")

# This is equivalent to: say_hello = my_decorator(say_hello)
say_hello()
print()
'''
o/p:
Before function runs
Hello!
After function runs
'''


# 7. Decorators with Arguments
# Most real functions have parameters, so we handle them using *args and **kwargs:
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before")
        result = func(*args, **kwargs)
        print("After")
        return result
    
    return wrapper

# 8. Returning Values
@my_decorator
def add(a, b):
    return a+b
print(add(10, 20))
print()



# Example for calculating function execution time
import time

def my_decorator(func):
    def wrapper(*args, **kwargs):
        before = time.time()
        result = func(*args, **kwargs)
        after = time.time()
        fname = func.__name__
        print(f"{fname} tood {after-before} seconds to run")
        return result

    return wrapper

@my_decorator
def myfunction(x):
    result = 0
    for i in range(1, x):
        result += i
    return result
myfunction(1000)