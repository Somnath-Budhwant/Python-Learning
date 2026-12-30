## Python Learning Journey
By Somnath, Pune

Learning Python from scratch before my Python, ML, Data Science and AI course.

## Day 1 (11 Dec 2026)
- How Python runs code: compiler, bytecode, PVM
- Python history and versions
- Installed Python 3.15 and VS Code
- First programs with print()

## Day 2 (12 Dec 2026)
- Variables as name tags on values in memory
- Assignment, reassignment, swap with a, b = b, a
- Syntax error vs runtime error (NameError)

## Day 3 (13 Dec 2026)
- Data types: int, float, str, bool, None
- type(), dynamic typing, 0.1 + 0.2 float behaviour

## Day 4 (15 Dec 2026)
- Type casting: int(), float(), str(), bool()
- ValueError for int("1.5")

## Day 5 (16 Dec 2026)
- Arithmetic operators, precedence
- Floor division and modulus with negative numbers
- ** goes right to left

## Day 6 (19 Dec 2026)
- Comments (# and inline)
- Input and output: input(), print(), sep, end, f-strings
- input() always returns str

## Day 7 (20 Dec 2026)
- Comparison operators: ==, !=, >, <, >=, <=
- = assigns a value to a name, == compares two values and gives True or False
- Chained comparison: 200 < price < 300
- Strings compare by character code: "a" is 97, "A" is 65
- "10" == 10 gives False with no error, "10" > 5 gives TypeError (runtime)

## Day 8 (21 Dec 2026)
- Logical operators: and, or, not
- and is True only when both sides are True, or is False only when both are False
- Short-circuit: False and ... and True or ... stop early, so the right side never runs
- and / or return one of the values, for example 0 or 5 gives 5, and 5 and 0 gives 0
- Assignment operators: +=, -=, *=, /=, //=, %=, **=
- x += 5 means x = x + 5. Python has no ++, so writing c++ gives SyntaxError
- Using a name before it exists gives NameError (runtime)
- Built-in names like sum should not be used as variable names (TypeError: 'int' object is not callable)

## Day 9 (24 Dec 2026)
- Assignment operators in practice: x += 5, score -= 8 then *= 2, total //= 7 then %= 5
- Predicted each step before running, and checked the output
- msg += " Somnath" joins text
- Using a name before creating it gives NameError (runtime)
- c++ is a SyntaxError, because Python has no ++ operator
- Built-in name clash: sum = 30 then sum([1, 2, 3]) gives TypeError: 'int' object is not callable

## Day 10 (25 Dec 2026)
- Membership operators: in, not in (checks values in lists, text, and dictionary keys)
- Identity operators: is, is not (checks whether two names point to the same object)
- == compares values, is compares identity

## Day 11 (27 Dec 2026)
- if, elif, else: only one branch runs, the first True condition wins
- elif is checked only when the earlier conditions are False
- Missing colon is a SyntaxError (compile time)

## Day 12 (29 Dec 2026)
- Nested if: an inner if runs only when the outer condition is True
- Indentation decides which else belongs to which if (nearest if above it at the same level)
- if a and b is a single-line rewrite of nested ifs, but check if an else is attached
- elif with and can replace nesting when the cases are a chain, and reads more easily
- Printed text should be spelled correctly, since the output is what the reader sees
- Day 12: nested if and elif

## Day 13 (30 Dec 2026)
- Loop : for loop for repeated tasks
- for loop works on range
