"""
PYTHON PROGRAMMING ASSIGNMENT 1 - QUESTION 46

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to accept five subject marks from the user and display their total.
"""

marks = [float(input(f"Marks {i+1}: ")) for i in range(5)]
print("Total marks =", sum(marks))
