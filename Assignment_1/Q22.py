"""
PYTHON PROGRAMMING ASSIGNMENT 1 - QUESTION 22

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to display the data type of different variables using type().
"""

items = {"name": "Anshuman", "marks": 89, "active": True, "cgpa": 8.7}
for key, value in items.items():
    print(key, value, type(value))
