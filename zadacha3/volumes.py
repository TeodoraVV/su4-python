# Модул volumes.py – обеми на тела
import math

def cube(a):
    # V = a^3
    return a ** 3

def box(a, b, c):
    # V = a * b * c
    return a * b * c

def cylinder(r, h):
    # V = pi * r^2 * h
    return math.pi * r ** 2 * h

def cone(r, h):
    # V = pi * r^2 * h / 3
    return math.pi * r ** 2 * h / 3

def sphere(r):
    # V = 4/3 * pi * r^3
    return 4 / 3 * math.pi * r ** 3
