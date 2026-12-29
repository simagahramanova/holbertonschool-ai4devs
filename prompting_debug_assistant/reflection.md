
# Reflection on AI-Assisted Debugging

## Introduction

I used the same debugging prompt on six short Python, C, and JavaScript snippets, then applied the proposed corrections and tested the results. The goal was to see how useful AI is for finding defects, explaining their causes, and suggesting changes, while also identifying where independent review is necessary. The examples covered syntax, array bounds, arithmetic, input handling, type coercion, and sorting behavior.

## AI Strengths

The AI was most effective on defects with a clear, local cause. It identified the missing colon in the Python function definition, the C loop's inclusive upper bound and overwritten total, the zero divisor after collecting five values, and the factorial loop that excluded its final value. It also explained two language-specific JavaScript issues: adding strings concatenates them, and the default array sort compares values lexicographically. These explanations connected each root cause to the observed behavior and led to concrete, testable changes.

The easiest cases were the syntax error and string concatenation because each had a direct correction. The factorial and numeric sort fixes were also simple to verify against known results. All six corrected programs passed their recorded tests, including the intended outputs and selected boundary cases.

## AI Weaknesses

The AI's main weakness in this exercise was limited scope, rather than a clearly incorrect primary diagnosis. Its first recommendations did not fully specify every robustness decision required for usable code. For example, a correct sum loop alone does not handle invalid pointers or a zero size; a corrected average divisor does not explain how to respond to nonnumeric input; and a sort comparator does not decide whether the caller's array should be mutated. The C array issue was hardest because out-of-bounds access has undefined behavior and appeared alongside an accumulation error.

My trust in the suggestions is therefore moderate and conditional. They were useful hypotheses, but only one correction approach per bug was tested. Passing the chosen tests does not establish correctness for all inputs or prove that no alternative is better.

## Human Role

Manual review determined how invalid data should be handled: retry input, raise an error, or return failure. I added empty-input and size checks, pointer validation, a supported factorial range, finite-price validation, and a copy before sorting. I also selected tests beyond the happy path, including empty collections, zero counts, nonnumeric values, and negative factorial input. Those choices depend on intended behavior and cannot be inferred from syntax alone.

## Conclusion

AI can speed up debugging by generating explanations and candidate fixes, especially for recognizable language errors. In real projects, it should complement—not replace—requirements review, code inspection, compilation, and tests. The strongest workflow is to use AI to form a hypothesis, then rely on human judgment and reproducible evidence to decide whether the fix is safe and complete.
