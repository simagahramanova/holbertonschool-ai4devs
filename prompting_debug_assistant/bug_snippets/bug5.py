#!/usr/bin/python3

import math

def calculate_circle(radius):
    circumference = 2 * math.pi * radius
    area = math.pi * radius
    return circumference, area

def process_numbers(numbers):
    result = ""

    for number in numbers:
        result += number

    return result

radius = input("Enter radius: ")

circumference, area = calculate_circle(radius)

print("Circumference:", circumference)
print("Area:", area)

numbers = [1, 2, 3, 4, 5]
print("Processed:", process_numbers(numbers))
