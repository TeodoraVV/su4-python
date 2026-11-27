# Модул fahrenheit.py – от Фаренхайт

def to_celsius(f):
    # C = (F - 32) * 5/9
    return (f - 32) * 5 / 9

def to_kelvin(f):
    # първо в Целзий, после + 273.15
    return (f - 32) * 5 / 9 + 273.15
