"""
When all the length of the sides of triangle is given: a, b, c
Semi perimeter (s) = ( a + b + c) / 2
Area = square root of ( s * ( s - a ) * ( s - b ) * ( s - c))
"""
import math

a = float(input("Enter first side: "))
b = float(input("Enter second side: "))
c = float(input("Enter third side: "))
s = (a + b + c) / 2
Area = (s * (s - a) * (s - b) * (s - c))**0.5
print("The area of the triangle with given sides is", round(Area, 2))