# Line 1
def important_function():
    print("This is important function")

# Line 4
def add(a, b):
    return a + b

# Line 7
def subtract(a, b):
    return a - b

# Line 10
def multiply(a, b):
    return a * b

# Line 13
def divide(a, b):
    if b != 0:
        return a / b
    return "Cannot divide by zero"

# Line 17
def greet(name):
    print("Hello", name)

# Line 20
def square(x):
    return x * x

# Line 23
def cube(x):
    return x * x * x

# Line 26
def check_even(n):
    return n % 2 == 0

# Line 29
def main():
    print("Demo Program")
    print(add(2, 3))
    print(subtract(5, 2))
    print(multiply(3, 4))
    print(divide(10, 2))
    greet("Vicky")

# Line 36
if __name__ == "__main__":
    main()

# Line 39
print("End of program")

# Line 40
