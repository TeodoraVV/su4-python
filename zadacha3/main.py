import volumes

print("Куб")
a = float(input("a = "))
print("Обем:", round(volumes.cube(a), 2))

print("Правоъгълен паралелепипед")
a = float(input("a = "))
b = float(input("b = "))
c = float(input("c = "))
print("Обем:", round(volumes.box(a, b, c), 2))

print("Цилиндър")
r = float(input("r = "))
h = float(input("h = "))
print("Обем:", round(volumes.cylinder(r, h), 2))

print("Конус")
r = float(input("r = "))
h = float(input("h = "))
print("Обем:", round(volumes.cone(r, h), 2))

print("Сфера")
r = float(input("r = "))
print("Обем:", round(volumes.sphere(r), 2))
