Bug 1 – bug1.py

Intended Behavior: Return the last n items of a list.
Issue Type: Off-by-one error.
Notes: The function fails when n == len(items).

Bug 2 – bug2.py

Intended Behavior: Calculate the sum and average of numbers.
Issue Type: Syntax error.
Notes: Missing colon in the function definition prevents the program from executing.

Bug 3 – bug3.py

Intended Behavior: Calculate the discounted price and total price of a list of items.
Issue Type: Logical error.
Notes: The discount is added instead of subtracted, and the total variable is overwritten instead of accumulated.

Bug 4 – bug4.py

Intended Behavior: Accept five numbers, calculate their total and average, and display the results.
Issue Type: Runtime exception.
Notes: Division by zero occurs because the average calculation uses an incorrect count. Non-numeric input can also cause a ValueError.

Bug 5 – bug5.py

Intended Behavior: Generate unique two-digit combinations and calculate the factorial of a number.
Issue Type: Off-by-one and loop logic errors.
Notes: The inner loop includes combinations with repeated digits, and the factorial loop excludes the final number.

Bug 6 – bug6.js

Intended Behavior: Calculate the total, discounted price, and average of a list of prices.
Issue Type: Logical errors, runtime errors, and data type misuse.
Notes: The loop exceeds the array boundary, the discount calculation is incorrect, the average calculation adds an extra value, and the if statement uses assignment instead of comparison.

Bug 7 – bug7.js

Intended Behavior: Calculate the sum of two numbers and the average of an array, then display a completion message.
Issue Type: Syntax errors.
Notes: The for loop is missing a closing parenthesis, and the final console.log() statement is missing a closing parenthesis. These errors prevent JavaScript from parsing and executing the program.
