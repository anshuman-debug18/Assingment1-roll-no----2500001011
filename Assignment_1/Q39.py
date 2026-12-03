"""
PYTHON PROGRAMMING ASSIGNMENT 1 - QUESTION 39

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to demonstrate the use of type() with string, list, tuple and dictionary variables.
"""

text = "Hello"
items = [1, 2]
values = (1, 2)
record = {"a": 1}
for obj in (text, items, values, record):
    print(type(obj))
