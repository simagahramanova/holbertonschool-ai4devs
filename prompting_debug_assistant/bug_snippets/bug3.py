#!/usr/bin/python3

def calculate_average(total, count):
    return total / count

def get_number():
    value = input("Enter a number: ")
    return int(value)

numbers = []

for i in range(5):
    numbers.append(get_number())

total = sum(numbers)

average = calculate_average(total, len(numbers) - 5)

print("Numbers:", numbers)
print("Total:", total)
print("Average:", average)
