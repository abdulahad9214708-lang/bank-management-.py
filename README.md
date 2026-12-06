# Bank Management System

A console-based Bank Management System developed using Python. This project allows users to create a bank account and perform basic banking operations through a simple menu-driven interface.

The main purpose of this project was to practice Object-Oriented Programming (OOP), conditional statements, loops, input validation, and exception handling in Python.

## Features

- Create a bank account with personal details.
- Select an account type (Savings, Fixed, or Current).
- Set a 4-digit PIN for account verification.
- View account details.
- Deposit money with PIN verification.
- Withdraw money with PIN verification.
- Three PIN attempts for deposit and withdrawal operations.
- Check for insufficient balance before withdrawal.
- Validate CNIC (13 digits) and phone number (11 digits).
- View transaction history.
- Handle invalid numerical inputs using exception handling.

## Concepts Used

This project helped me practice the following Python concepts:

- **Object-Oriented Programming (OOP):** Used a class and object to manage bank account information and operations.
- **Classes and Objects:** Created a `Bank_account` class to represent a bank account.
- **Constructor (`__init__`):** Initialized account details and balance.
- **Methods:** Used separate methods for displaying account details, depositing money, and withdrawing money.
- **Conditional Statements:** Used `if`, `elif`, and `else` to control program flow.
- **Loops:** Used `while` and `for` loops for menu operations, input validation, and PIN attempts.
- **Lists:** Stored transaction records in a list.
- **Tuples:** Used tuples to organize transaction information.
- **Exception Handling:** Used `try` and `except` to handle invalid numerical inputs.
- **Input Validation:** Checked CNIC, phone number, account type, and PIN formats.
- **String Methods:** Used `strip()`, `lower()`, and `isdigit()` to validate user input.

## How It Works

1. The program welcomes the user.
2. The user enters their personal and account information.
3. The program validates CNIC, phone number, account type, and PIN.
4. A bank account object is created with an initial balance of zero.
5. The user can select operations from the main menu.
6. PIN verification is required before depositing or withdrawing money.
7. The program updates the account balance and records transactions.
8. The user can view account details and transaction history.

## Requirements

- Python 3.6 or higher
- No external libraries required.

## How to Run

1. Download or clone this repository.
2. Open the project folder in VS Code or a terminal.
3. Run the Python file:

```bash
python main.py
```

*Note: Replace `main.py` with your actual Python file name if it is different.*

## Current Limitations

- Account data is stored in memory only.
- Account information and transaction history are lost when the program closes.
- Only one bank account is managed during a program session.
- This is a learning project, not a real banking application.

## Future Improvements

- Add permanent data storage using SQLite.
- Support multiple bank accounts.
- Add a feature to update account information.
- Improve transaction history with dates and transaction details.
- Add a more advanced account management system.

## Author

**Abdul Ahad**

A Python learner working on improving programming logic, problem-solving skills, and Object-Oriented Programming through practical projects.
