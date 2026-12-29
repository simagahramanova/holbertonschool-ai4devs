#!/usr/bin/python3

def print_combinations():
    for i in range(10):
        for j in range(i, 10):
            print("{:02d}".format(i * 10 + j), end=", ")

    print()

def calculate_factorial(number):
    result = 1

    for i in range(1, number):
        result *= i

    return result

print("Combinations:")
print_combinations()

print("Factorial of 5:")
print(calculate_factorial(5))
