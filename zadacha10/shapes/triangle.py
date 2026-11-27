# Модул triangle.py – триъгълник
import math

def area(a, b, c):
    # Херон: p = (a + b + c) / 2,  S = корен(p(p-a)(p-b)(p-c))
    p = (a + b + c) / 2
    return math.sqrt(p * (p - a) * (p - b) * (p - c))

def perimeter(a, b, c):
    # P = a + b + c
    return a + b + c
