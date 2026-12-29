# Debugging Reports

## Bug Report – [bug1.py](bug_snippets/bug1.py)
- **File Name**: `bug1.py` → [bug1_fixed.py](bug_fixes/bug1_fixed.py)
- **Summary**: The program failed to start because of a Python syntax error.
- **Root Cause**: The `calculate_sum` function definition omitted its required colon.
- **Resolution**:
  - **AI Suggestion**: Add a colon after the function parameters.
  - **Manual Edits**: Added return values to both calculation functions, rejected an empty list with `ValueError`, and placed the example calls under a main guard.
- **Lesson Learned**: Syntax errors prevent the entire module from running. Test normal and boundary inputs such as an empty list.

## Bug Report – [bug2.c](bug_snippets/bug2.c)
- **File Name**: `bug2.c` → [bug2_fixed.c](bug_fixes/bug2_fixed.c)
- **Summary**: The sum and average calculations were incorrect and could access memory out of bounds or divide by zero.
- **Root Cause**: The loop used `i <= size`, which reads past the array, and assigned each element to `total` instead of accumulating it. A non-positive size is invalid for averaging.
- **Resolution**:
  - **AI Suggestion**: Use `i < size`, add each element to the running total, and reject a non-positive size.
  - **Manual Edits**: Added status-returning sum and average functions with pointer and size checks, then handled failure in `main`.
- **Lesson Learned**: C array upper bounds are exclusive; accumulation requires `+=`. Validate sizes and output pointers before using them.

## Bug Report – [bug3.py](bug_snippets/bug3.py)
- **File Name**: `bug3.py` → [bug3_fixed.py](bug_fixes/bug3_fixed.py)
- **Summary**: The program raised a division-by-zero error after collecting five numbers.
- **Root Cause**: `len(numbers) - 5` equals zero after exactly five entries. Nonnumeric input also caused `ValueError` during conversion.
- **Resolution**:
  - **AI Suggestion**: Divide by `len(numbers)` and retry input when integer conversion fails.
  - **Manual Edits**: Added a positive-count check to the average function and moved the interactive example into `main`.
- **Lesson Learned**: Derive counts from collected data, validate divisors, and handle malformed input where it is converted.

## Bug Report – [bug4.c](bug_snippets/bug4.c)
- **File Name**: `bug4.c` → [bug4_fixed.c](bug_fixes/bug4_fixed.c)
- **Summary**: The factorial function returned `24` for `5` instead of `120`.
- **Root Cause**: The loop condition `i < number` stopped before multiplying by the input value.
- **Resolution**:
  - **AI Suggestion**: Include the input value by using `i <= number`.
  - **Manual Edits**: Added a result pointer and rejected negative values and values above `20` to keep the `unsigned long long` result within range.
- **Lesson Learned**: Check whether loop endpoints should be inclusive. Test `0!`, which is `1`, as well as positive values.

## Bug Report – [bug5.js](bug_snippets/bug5.js)
- **File Name**: `bug5.js` → [bug5_fixed.js](bug_fixes/bug5_fixed.js)
- **Summary**: Cart prices were concatenated as strings, producing an invalid subtotal and `NaN` tax.
- **Root Cause**: `total += price` performed string concatenation after the first addition because prices were strings.
- **Resolution**:
  - **AI Suggestion**: Convert each price to a number before adding it.
  - **Manual Edits**: Added a `Number.isFinite` check and throw `TypeError` for nonnumeric prices.
- **Lesson Learned**: JavaScript's `+` operator can concatenate strings. Validate and normalize values at the data boundary.

## Bug Report – [bug6.js](bug_snippets/bug6.js)
- **File Name**: `bug6.js` → [bug6_fixed.js](bug_fixes/bug6_fixed.js)
- **Summary**: The program reported `95` as the highest score instead of `100`.
- **Root Cause**: JavaScript's default `Array.prototype.sort()` compares values lexicographically, not numerically.
- **Resolution**:
  - **AI Suggestion**: Pass a numeric comparator, `(a, b) => a - b`, to `sort()`.
  - **Manual Edits**: Sorted a copy to preserve the caller's array and rejected non-arrays and empty arrays.
- **Lesson Learned**: Specify comparison behavior when sorting numbers, and test edge cases such as empty collections.
