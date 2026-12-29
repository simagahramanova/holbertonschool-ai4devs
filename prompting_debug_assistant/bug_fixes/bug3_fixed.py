def calculate_average(total, count):
    if count <= 0:
        raise ValueError("count must be positive")
    return total / count


def get_number():
    while True:
        try:
            return int(input("Enter a number: "))
        except ValueError:
            print("Please enter a whole number.")


def main():
    numbers = [get_number() for _ in range(5)]
    total = sum(numbers)
    average = calculate_average(total, len(numbers))

    print("Numbers:", numbers)
    print("Total:", total)
    print("Average:", average)


if __name__ == "__main__":
    main()
