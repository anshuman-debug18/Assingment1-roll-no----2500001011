"""
PYTHON PROGRAMMING ASSIGNMENT 1 - QUESTION 15

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to calculate the total and average of five subject marks.
"""

marks = [float(input(f"Enter marks for subject {i+1}: ")) for i in range(5)]
print("Total =", sum(marks))
print("Average =", sum(marks) / 5)
