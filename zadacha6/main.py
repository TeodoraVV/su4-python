import vat
import discount
import increase

price = float(input("Цена: "))
vat_percent = float(input("ДДС (%): "))
discount_percent = float(input("Отстъпка (%): "))
increase_percent = float(input("Увеличение (%): "))

print("С ДДС:", round(vat.add_vat(price, vat_percent), 2))
print("След отстъпка:", round(discount.apply_discount(price, discount_percent), 2))
print("След увеличение:", round(increase.apply_increase(price, increase_percent), 2))
