import perimeters

print("Триъгълник")
a = float(input("a = "))
b = float(input("b = "))
c = float(input("c = "))
print("Обиколка:", perimeters.triangle(a, b, c))

print("Квадрат")
a = float(input("a = "))
print("Обиколка:", perimeters.square(a))

print("Правоъгълник")
a = float(input("a = "))
b = float(input("b = "))
print("Обиколка:", perimeters.rectangle(a, b))

print("Ромб")
a = float(input("a = "))
print("Обиколка:", perimeters.rhombus(a))

print("Трапец")
a = float(input("Основа a = "))
b = float(input("Основа b = "))
c = float(input("Бедро c = "))
d = float(input("Бедро d = "))
print("Обиколка:", perimeters.trapezoid(a, b, c, d))
