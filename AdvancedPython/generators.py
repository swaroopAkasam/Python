'''Generators in Python are a powerful feature that let you produce values one at a time, on demand, 
instead of computing and storing everything at once. 
Think of them as a “lazy” way to handle data.

1. What is a Generator?

A generator is a special type of iterator that:
    Generates values one at a time
    Uses the keyword yield instead of return
    Remembers its state between calls

2. How Generators Work
When you call a generator function:
g = gen()
It does NOT run immediately
It returns a generator object
To execute it, you use:
next(g)
'''

# Example:
def count_up_to(n):
    i = 1
    while i <= n:
        yield i
        i += 1

g = count_up_to(3)

print(next(g))  # 1
print(next(g))  # 2
print(next(g))  # 3
# print(next(g)) # raises StopIteration
print()

'''
3. yield vs return

| Feature       | `return`     | `yield`            |
| ------------- | ------------ | ------------------ |
| Ends function | Yes          | No                 |
| Saves state   | No           | Yes                |
| Output        | Single value | Sequence of values |

4. Generator vs List
| Feature  | List        | Generator         |
| -------- | ----------- | ----------------- |
| Memory   | High        | Very low          |
| Speed    | Fast access | Slower per item   |
| Use case | Small data  | Large/stream data |
'''

# Using Generators with for Loop
def countdown(n):
    while n > 0:
        yield n
        n -= 1

for num in countdown(3):
    print(num)

# Real-Life Example
def read_file(file):
    for line in file:
        yield line
# Instead of loading entire file into memory.

# Infinite Generator Example
def infinite():
    i = 1
    while True:
        yield i
        i += 1


