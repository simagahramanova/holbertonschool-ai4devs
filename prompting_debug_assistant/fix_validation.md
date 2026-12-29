# Fix Validation

## Bug 1 – [bug1_fixed.py](bug_fixes/bug1_fixed.py)
- **Input**: `a=10`, `b=20`; numbers `[10, 20, 30, 40]`.
- **Expected Output**: `Sum: 30`; `Average: 25.0`.
- **Actual Output**: `Sum: 30`; `Average: 25.0`. ✅
- **Input**: Empty list for the average function.
- **Expected Output**: Reject the input with `ValueError`.
- **Actual Output**: Raised `ValueError`. ✅

## Bug 2 – [bug2_fixed.c](bug_fixes/bug2_fixed.c)
- **Build**: Compiled with C99, `-Wall -Wextra -Werror`.
- **Input**: Numbers `{10, 20, 30, 40, 50}`, size `5`.
- **Expected Output**: Total `150`; average `30`.
- **Actual Output**: Total `150`; average `30`. ✅
- **Input**: Size `0` passed to the sum and average functions.
- **Expected Output**: Reject both calls without accessing the array or dividing by zero.
- **Actual Output**: Both functions returned failure. ✅

## Bug 3 – [bug3_fixed.py](bug_fixes/bug3_fixed.py)
- **Input**: `oops`, followed by `10, 20, 30, 40, 50`.
- **Expected Output**: Reject and retry the invalid entry; report average `30.0`.
- **Actual Output**: Printed the retry message and average `30.0`. ✅
- **Input**: Count `0` passed to the average function.
- **Expected Output**: Reject the input with `ValueError`.
- **Actual Output**: Raised `ValueError`. ✅

## Bug 4 – [bug4_fixed.c](bug_fixes/bug4_fixed.c)
- **Build**: Compiled with C99, `-Wall -Wextra -Werror`.
- **Input**: Factorial of `5`.
- **Expected Output**: `120`.
- **Actual Output**: `120`. ✅
- **Input**: Factorial of `0`.
- **Expected Output**: `1`.
- **Actual Output**: `1`. ✅
- **Input**: Factorial of `-1`.
- **Expected Output**: Reject the input.
- **Actual Output**: The function returned failure. ✅

## Bug 5 – [bug5_fixed.js](bug_fixes/bug5_fixed.js)
- **Input**: Prices `["12.50", "4.25", "8.00"]`, tax rate `0.08`.
- **Expected Output**: Subtotal `24.75`, tax `1.98`, total `26.73`.
- **Actual Output**: Subtotal `24.75`, tax `1.98`, total `26.73`. ✅
- **Input**: A nonnumeric price.
- **Expected Output**: Reject it with `TypeError`.
- **Actual Output**: Raised `TypeError`. ✅

## Bug 6 – [bug6_fixed.js](bug_fixes/bug6_fixed.js)
- **Input**: Scores `[72, 95, 88, 61, 100]`.
- **Expected Output**: Highest score `100`.
- **Actual Output**: Highest score `100`. ✅
- **Input**: An empty score list.
- **Expected Output**: Reject it with an error.
- **Actual Output**: Rejected the list with an error. ✅
