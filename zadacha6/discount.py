# Модул discount.py – отстъпка

def apply_discount(price, percent):
    # нова цена = цена - цена * процент / 100
    return price - price * percent / 100
