# Модул kelvin.py – от Келвин

def to_celsius(k):
    # C = K - 273.15
    return k - 273.15

def to_fahrenheit(k):
    # първо в Целзий, после във Фаренхайт
    return (k - 273.15) * 9 / 5 + 32
