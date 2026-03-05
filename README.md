# Quick-Calc

Quick-Calc is a simple calculator application developed for the **Software Testing & Quality Assurance** assignment.  
The project demonstrates the implementation of basic arithmetic operations together with a structured testing strategy using automated tests.

The application supports the following operations:

- Addition
- Subtraction
- Multiplication
- Division (with division-by-zero handling)
- Clear (reset result to 0)

The primary goal of this project is to demonstrate **clean code practices, version control usage, and automated software testing** using Python and PyTest.

---

# Project Structure


swe-testing-assignment/
│
├── quick_calc/
│ ├── init.py
│ └── calculator.py
│
├── tests/
│ ├── test_calculator_unit.py
│ └── test_calculator_integration.py
│
├── README.md
├── TESTING.md
└── .gitignore


---

# Features

The Quick-Calc application provides the following functionality:

| Operation | Description |
|--------|-------------|
| Addition | Adds two numbers |
| Subtraction | Subtracts one number from another |
| Multiplication | Multiplies two numbers |
| Division | Divides two numbers and safely handles division by zero |
| Clear | Resets the current value to zero |

---

## Example Usage

```python
from quick_calc.calculator import add, subtract, multiply, divide

print(add(5,3))
print(subtract(10,4))
print(multiply(6,7))
print(divide(20,5))



# Setup Instructions

## 1. Clone the repository


git clone https://github.com/
<your-username>/swe-testing-assignment.git
cd swe-testing-assignment


## 2. Create a virtual environment


python -m venv .venv


Activate it:

**Windows (PowerShell)**


..venv\Scripts\Activate.ps1


**Mac/Linux**


source .venv/bin/activate


## 3. Install dependencies


pip install pytest


---

# Running the Application

This project focuses on testing the calculator logic rather than providing a user interface.  
The calculator functions can be used directly from the `calculator.py` module.

---

# Running the Test Suite

Run all tests using the following command:


python -m pytest


This command will execute both:

- Unit tests
- Integration tests

Example output:


================ test session starts ================
collected 11 items

tests/test_calculator_integration.py ..
tests/test_calculator_unit.py .........

================ 11 passed ==========================


---

# Testing Framework Research

## PyTest

PyTest is a popular Python testing framework that allows developers to write simple and readable tests using plain `assert` statements. It provides powerful features such as fixtures, parameterized testing, detailed failure reports, and automatic test discovery. Because of its simplicity and flexibility, PyTest is widely used in professional Python projects.

## Unittest

Unittest is the built-in testing framework included in Python’s standard library. It follows a more traditional object-oriented testing structure where tests are organized into classes and use specialized assertion methods. While it is stable and widely supported, it often requires more boilerplate code compared to PyTest.

## Framework Choice

For this project, **PyTest was selected** because it allows faster development of tests, produces clearer output, and requires less boilerplate code. Its automatic test discovery and simple syntax make it especially suitable for small projects like this calculator application.

---

# Versioning

This project follows **Semantic Versioning**.

Current release:


v1.0


The v1.0 release represents the completed calculator implementation including:

- Calculator operations
- Unit tests
- Integration tests
- Documentation

---

# Technologies Used

- Python 3
- PyTest
- Git
- GitHub
- Visual Studio Code

---

# Author

Uditha Herath  
University Assignment – Software Testing & Quality Assurance