# Website URL Security Checker

A simple Python application that checks whether a website URL uses a secure (`HTTPS`) or non-secure (`HTTP`) protocol. It also validates the input and alerts the user if the URL is incomplete.

## Features

- Detects HTTPS (Secure)
- Detects HTTP (Not Secure)
- Validates URL format
- Beginner-friendly Python project

## Technologies

- Python 3

## How It Works

1. Enter a website URL.
2. The program checks the beginning of the URL.
3. It displays whether the website uses:
   - **HTTPS** (Secure)
   - **HTTP** (Not Secure)
4. If the URL is incomplete or missing the protocol, an error message is displayed.

## Example Output

### HTTPS Website

```
WEBSITE URL SECURITY CHECKER

Enter a website URL: https://www.google.com

This website uses HTTPS (secure)
```

### HTTP Website

```
WEBSITE URL SECURITY CHECKER

Enter a website URL: http://example.com

This website uses HTTP (not secure)
```

### Invalid URL

```
WEBSITE URL SECURITY CHECKER

Enter a website URL: www.google.com

This does not look like a complete URL.
```

## Screenshots

### Project Code

![Project Code](images/code.png)

### Invalid URL Example

![Invalid URL](images/invalid-url.png)

### HTTPS Example

![HTTPS Example](images/https-example.png)

## Project Objective

This project demonstrates the use of conditional statements, string methods, and user input validation in Python. It forms part of my **Python Solutions** repository, where I build practical software solutions to everyday problems and strengthen my software engineering skills.