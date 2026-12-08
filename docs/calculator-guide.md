# Calculator Guide

This guide explains how the command-line calculator works and gives examples you can try.

## Start the program

From the repository folder, run:

```bash
python calculator.py
```

The program asks for two numbers and an operator. For example:

```text
Simple Calculator
Operations: +  -  *  /  //  %  **
Enter q when asked for the first number to quit.

First number (or q to quit): 12
Operator: *
Second number: 4
Result: 48
```

## Try these calculations

| First number | Operator | Second number | Result |
|---:|:---:|---:|---:|
| 15 | + | 7 | 22 |
| 15 | - | 7 | 8 |
| 6 | * | 7 | 42 |
| 20 | / | 4 | 5 |
| 17 | // | 5 | 3 |
| 17 | % | 5 | 2 |
| 3 | ** | 2 | 9 |

## How the code is organized

- `calculate()` performs the arithmetic and checks the result.
- `read_number()` converts text input into a valid finite number.
- `main()` handles the interactive loop and displays results or helpful errors.

Keeping the calculation logic separate from the user interface makes it easier to test.

## Error handling examples

- Dividing by zero displays a math error instead of crashing.
- Typing text where a number is expected displays an input error.
- Unsupported operators are rejected.
- Infinite, undefined, or complex-number results are outside the scope of this calculator.

## Run the tests

```bash
python -m unittest discover -v
```

Try adding a new feature, write a test for it first, then implement the feature and run the full test suite again.
