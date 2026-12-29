# AI Debug Log

The following prompt was applied to each snippet:

> "This code throws an error / doesn't behave as expected. Can you identify and explain the issue and how to fix it?"

## Bug 1 – [bug1.py](bug1.py)

**AI Diagnosis**: The `calculate_sum` function definition is missing a colon. Python raises a `SyntaxError` while parsing the file, so none of the code runs.

**Suggested fix**: Add a colon to the function definition:

```python
def calculate_sum(a, b):
```

**Alternative Fixes Tested**: None.

**Result**: The fix passed: a corrected copy printed `Sum: 30` and `Average: 25.0`.

## Bug 2 – [bug2.c](bug2.c)

**AI Diagnosis**: The loop condition `i <= size` accesses `numbers[size]`, which is outside the array. Also, `total = numbers[i]` overwrites the running total instead of adding each item. A zero `size` would also make the average calculation divide by zero.

**Suggested fix**: In `calculate_sum`, stop before the array bound and accumulate each value:

```c
for (int i = 0; i < size; i++)
{
    total += numbers[i];
}
```

In `main`, reject a non-positive size before calculating the average:

```c
if (size <= 0)
{
    fprintf(stderr, "size must be positive\n");
    return 1;
}
```

**Alternative Fixes Tested**: None.

**Result**: The combined fix passed: the provided array produced total `150` and average `30`, and a size of `0` was rejected before division.

## Bug 3 – [bug3.py](bug3.py)

**AI Diagnosis**: After collecting five numbers, `len(numbers) - 5` is zero, so the average calculation raises `ZeroDivisionError`. Nonnumeric input also raises `ValueError` during `int` conversion.

**Suggested fix**: Use the number of collected values as the divisor, and retry when input is not an integer:

```python
def get_number():
    while True:
        try:
            return int(input("Enter a number: "))
        except ValueError:
            print("Please enter a whole number.")

average = calculate_average(total, len(numbers))
```

**Alternative Fixes Tested**: None.

**Result**: The combined fix passed: invalid input was retried and the five valid numbers produced average `30.0`.

## Bug 4 – [bug4.c](bug4.c)

**AI Diagnosis**: `i < number` stops the factorial loop before multiplying by `number`. For 5, it computes `4!` and returns `24` instead of `120`.

**Suggested fix**: Include `number` in the loop:

```c
for (int i = 1; i <= number; i++)
```

**Alternative Fixes Tested**: None.

**Result**: The fix passed: the corrected copy printed `Factorial of 5: 120`.

## Bug 5 – [bug5.js](bug5.js)

**AI Diagnosis**: Cart prices are strings. The first `total += price` converts the running total to a string, so subsequent prices concatenate instead of being added. The resulting subtotal cannot be multiplied numerically for tax, producing `NaN`.

**Suggested fix**: Convert each price to a number as it is added:

```javascript
total += Number(price);
```

**Alternative Fixes Tested**: None.

**Result**: The fix passed: the corrected copy printed subtotal `24.75`, tax `1.98`, and total `26.73`.

## Bug 6 – [bug6.js](bug6.js)

**AI Diagnosis**: JavaScript's default `Array.prototype.sort()` compares values as strings. The sorted list ends in `95`, so the function reports `95` instead of the numeric maximum `100`.

**Suggested fix**: Provide a numeric comparison function:

```javascript
const orderedScores = scores.sort((a, b) => a - b);
```

**Alternative Fixes Tested**: None.

**Result**: The fix passed: the corrected copy printed top score `100`.
