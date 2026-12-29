## Bug 1 – [bug1.py](bug1.py)
**Intended Behavior**: Calculate and print the sum of two numbers, then print the average of a list.
**Issue Type**: Syntax error.
**Notes**: The `calculate_sum` function definition is missing a colon.

## Bug 2 – [bug2.c](bug2.c)
**Intended Behavior**: Calculate and display the sum and average of an integer array.
**Issue Type**: Off-by-one error, logical error, and potential runtime error.
**Notes**: The loop accesses beyond the array's end because it uses `i <= size`. It overwrites `total` instead of accumulating values.

## Bug 3 – [bug3.py](bug3.py)
**Intended Behavior**: Read five numbers from the user and display their list, total, and average.
**Issue Type**: Runtime exception.
**Notes**: The average calculation divides by `len(numbers) - 5`, which is zero after five inputs. Non-numeric input also raises a `ValueError`.

## Bug 4 – [bug4.c](bug4.c)
**Intended Behavior**: Print number combinations from 00 to 99 and calculate the factorial of a number.
**Issue Type**: Off-by-one error.
**Notes**: The factorial loop stops before multiplying by `number`, so the result for 5 is 24 instead of 120.

## Bug 5 – [bug5.js](bug5.js)
**Intended Behavior**: Add shopping-cart prices, calculate tax, and print the subtotal, tax, and total.
**Issue Type**: Data type misuse.
**Notes**: The prices are strings, so `+=` concatenates them instead of adding numeric values. Converting the subtotal to a number for tax calculation produces `NaN`.

## Bug 6 – [bug6.js](bug6.js)
**Intended Behavior**: Find and print the highest score in a list.
**Issue Type**: Library misuse.
**Notes**: `Array.prototype.sort()` sorts numbers as strings by default, so the final item is not necessarily the highest numeric score.
