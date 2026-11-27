# Модул perimeters.py – обиколки на фигури

def triangle(a, b, c):
    # P = a + b + c
    return a + b + c

def square(a):
    # P = 4 * a
    return 4 * a

def rectangle(a, b):
    # P = 2 * (a + b)
    return 2 * (a + b)

def rhombus(a):
    # P = 4 * a (всички страни са равни)
    return 4 * a

def trapezoid(a, b, c, d):
    # P = a + b + c + d
    return a + b + c + d
