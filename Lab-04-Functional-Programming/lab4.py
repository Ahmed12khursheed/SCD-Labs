from functools import reduce

# TASK 1
def process_list(func, data):
    result = []
    for item in data:
        result.append(func(item))
    return result


# Original functions
def square(x): return x ** 2
def cube(x): return x ** 3
def double(x): return x * 2

# 5 additional operations
def add(x): return x + 10
def subtract(x): return x - 3
def divide(x): return x / 2
def modulus(x): return x % 3
def multiply(x): return x * 4

numbers = [1, 2, 3, 4, 5]

print("Original  :", numbers)
print("Squared   :", process_list(square, numbers))
print("Cubed     :", process_list(cube, numbers))
print("Doubled   :", process_list(double, numbers))
print("Add 10    :", process_list(add, numbers))
print("Subtract 3:", process_list(subtract, numbers))
print("Divide 2  :", process_list(divide, numbers))
print("Modulus 3 :", process_list(modulus, numbers))
print("Multiply 4:", process_list(multiply, numbers))

# TASK 2
marks = [45, 78, 32, 90, 55, 67, 48, 85, 60, 29]
print("Original marks     :", marks)

# map(): curve +5% (cap at 100)
curved = list(map(lambda m: min(round(m * 1.05, 2), 100), marks))
print("Curved marks (+5%) :", curved)

# filter(): keep passing marks
passing = list(filter(lambda m: m >= 50, curved))
print("Passing marks (>= 50):", passing)

# reduce(): average
total = reduce(lambda a, b: a + b, passing)
average = total / len(passing)
print("Average mark       :", round(average, 2))

# TASK 3
def flatten_list(nested):
    if not nested:
        return []
    first, rest = nested[0], nested[1:]
    if isinstance(first, list):
        return flatten_list(first) + flatten_list(rest)
    return [first] + flatten_list(rest)


print("\nTASK 3")
tests = [
    [1, [2, [3, 4], 5]],
    [[1, 2], [3, [4, [5, 6]]], 7],
    [],
    [1, 2, 3],
]
for t in tests:
    print(t, "->", flatten_list(t))
