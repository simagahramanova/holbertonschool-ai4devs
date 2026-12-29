def calculate_sum(a, b):
    result = a + b
    print("Sum:", result)
    return result


def calculate_average(numbers):
    if not numbers:
        raise ValueError("cannot calculate the average of an empty list")

    average = sum(numbers) / len(numbers)
    print("Average:", average)
    return average


if __name__ == "__main__":
    numbers = [10, 20, 30, 40]
    calculate_sum(10, 20)
    calculate_average(numbers)
