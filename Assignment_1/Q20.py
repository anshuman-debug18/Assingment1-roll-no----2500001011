"""
PYTHON PROGRAMMING ASSIGNMENT 1 - QUESTION 20

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to calculate the quotient and remainder of two numbers.
"""

a = float(input("First number: "))
b = float(input("Second number: "))
if b != 0:
    print("Quotient =", a // b)
    print("Remainder =", a % b)
else:
    print("Division by zero is not allowed.")
