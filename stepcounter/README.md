# 💰 Profit Counter

A simple Python application that calculates how much money is still needed to reach a **daily profit target**.

The program asks the user to enter their daily target and current profit, then calculates whether the target has been reached or exceeded.

## Features

* Set a daily profit target
* Enter the current profit made
* Calculates the remaining amount needed
* Detects when the daily target has been exceeded
* Displays the amount by which the target was exceeded
* Beginner-friendly Python project

## Technologies

* Python 3

## How It Works

1. The program asks for your **daily profit target**.
2. Enter how much profit you have made so far.
3. The program calculates:

```text
Remaining = Daily Target - Current Profit
```

4. If there is still money required to reach the target, the program displays the remaining amount.
5. If the target has already been reached or exceeded, the program displays a congratulations message.

## Example Output

### Target Not Yet Reached

```text
PROFITS COUNTER

What is your daily profits target? 1000
How much have you made so far? 650

You need R350 more money to reach your target!
```

### Target Exceeded

```text
PROFITS COUNTER

What is your daily profits target? 1000
How much have you made so far? 1250

Congratulations! You have exceeded your target by R250!
```

### Target Reached Exactly

```text
PROFITS COUNTER

What is your daily profits target? 1000
How much have you made so far? 1000

Congratulations! You have reached your target!
```

## Project Code

```python
print("PROFITS COUNTER")

daily_target = int(input("What is your daily profits target? "))
current_balance = int(input("How much have you made so far? "))

remaining = daily_target - current_balance

if remaining > 0:
    print(f"You need R{remaining} more money to reach your target!")
else:
    print(f"Congratulations! You have exceeded your target by R{-remaining}!")
```

## Screenshots

### Project Code

![Profit Counter Code](images/output.png)

## Project Objective

This project demonstrates the use of **variables, user input, arithmetic operations, conditional statements, and f-strings in Python**.

It forms part of my **Python Solutions** repository, where I build small practical applications to strengthen my Python programming, problem-solving, and software engineering skills.

## Future Improvements

Possible improvements include:

* Accept decimal values using `float`
* Handle invalid user input
* Track profits across multiple days
* Calculate daily profit percentages
* Store results in a file or database
* Add a graphical user interface (GUI)
* Turn the application into a simple trading journal or profit tracker
