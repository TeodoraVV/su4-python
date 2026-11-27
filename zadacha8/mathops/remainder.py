# Модул remainder.py – остатък

def remainder(a, b):
    # остатък при целочислено деление
    if b == 0:
        return "Грешка: деление на 0!"
    return a % b
