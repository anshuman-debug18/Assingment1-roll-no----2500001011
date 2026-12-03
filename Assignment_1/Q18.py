"""
PYTHON PROGRAMMING ASSIGNMENT 1 - QUESTION 18

Student Name : Anshuman
Roll Number  : 2500001011

Question:
Write a program to calculate the volume of a cube and a cuboid.
"""

side = float(input("Cube side: "))
l, w, h = map(float, input("Cuboid length breadth height: ").split())
print("Cube volume =", side ** 3)
print("Cuboid volume =", l * w * h)
