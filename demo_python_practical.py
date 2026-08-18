# Demo Python Practical
# This is a simple Python program for practicing GitHub uploads.

def greet(name):
    return f"Hello, {name}! Welcome to Python."

def calculate_sum(a, b):
    return a + b

def main():
    name = input("Enter your name: ")
    print(greet(name))

    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = calculate_sum(a, b)
    print(f"The sum of {a} and {b} is {result}.")

if __name__ == "__main__":
    main()
