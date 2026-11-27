# Модул vat.py – начисляване на ДДС

def add_vat(price, percent):
    # нова цена = цена + цена * процент / 100
    return price + price * percent / 100
