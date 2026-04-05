'''
In Python, “dunder” methods (short for double underscore methods)
are special methods with names like __init__, __str__, etc.
They’re also called magic methods because they let you define how your objects behave with built-in 
Python operations.
'''

# 1. Constructor
class Person:
    def __init__(self, name):
        self.name = name

p = Person("Alice")

# 2. String Representation
class Person:
    def __str__(self):
        return "Person object"

print(Person())
#  __str__ controls what gets printed.

# 3 Operator Overloading
class Number:
    def __init__(self, value):
        self.value = value
    
    def __add__(self, other):
        return Number(self.value + other.value)

a = Number(5)
b = Number(3)
c = a + b

# 4. Comparison
class Number:
    def __eq__(self, other):
        return self.value == other.value

        



