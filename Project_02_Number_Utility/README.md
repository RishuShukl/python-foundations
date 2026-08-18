# Number Utility

A simple Python-based utility program that performs common numerical operations on a user-provided number.

This project was built to practice **functions, conditionals, loops, user input, and basic mathematical operations** in Python.

## Features

The program allows the user to:

1. Check whether a number is **Even or Odd**
2. Check whether a number is **Prime or Not Prime**
3. Calculate the **Factorial** of a number

## Concepts Practiced

- Variables
- User Input
- Type Conversion
- Functions
- `if-elif-else` Conditional Statements
- `for` Loops
- `range()`
- Modulus Operator (`%`)
- Mathematical Operations
- `return` Statement
- Formatted Strings (f-strings)
- Basic Algorithmic Thinking

## How It Works

1. The program asks the user to enter a number.
2. It displays a menu containing three operations.
3. The user selects an operation.
4. The corresponding function is called.
5. The result is displayed on the screen.

### Example Menu

```text
Select to get ahead from options below-
1. Check even or odd.
2. Check prime or not.
3. Find factorial.
```

## Functions

### 1. `check_evenorodd(number)`

Checks whether the given number is even or odd.

The program uses the modulus operator:

```python
number % 2
```

If the remainder is `0`, the number is even; otherwise, it is odd.

### 2. `primecheck(number)`

Checks whether the given number is a prime number.

Instead of checking every number up to `number - 1`, the program checks divisors only up to the square root of the number:

```python
int(number ** 0.5) + 1
```

This makes the prime-checking process more efficient.

### 3. `factorialcheck(number)`

Calculates the factorial of a non-negative number using a `for` loop.

For example:

```text
5! = 5 × 4 × 3 × 2 × 1 = 120
```

Negative numbers are rejected because factorial is not defined for negative integers.

## Project Structure

```text
project-02-number-utility/
│
├── main.py
└── README.md
```

## How to Run

Make sure Python is installed on your system.

Run the program using:

```bash
python main.py
```

Then enter a number and select an operation from the menu.

## Sample Output

```text
Please give a number to continue
7

Select to get ahead from options below-
1. Check even or odd.
2. Check prime or not.
3. Find factorial.

2

is prime
```

## Future Improvements

Possible improvements for future versions:

- Add a loop so the user can perform multiple operations without restarting.
- Add better input validation.
- Handle invalid/non-numeric input using exception handling.
- Add more mathematical utilities such as:
  - Fibonacci series
  - Palindrome check
  - Armstrong number check
  - Perfect number check
  - GCD and LCM
- Improve the menu and user interface.

## Learning Outcome

This project helped me understand how to divide a program into **reusable functions** and apply Python's basic control-flow concepts to solve different numerical problems.

It is part of my **Python Foundations** learning journey.