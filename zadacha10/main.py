import shapes

print("Квадрат")
a = float(input("a = "))
print("Лице:", shapes.square.area(a), " Обиколка:", shapes.square.perimeter(a))

print("Правоъгълник")
a = float(input("a = "))
b = float(input("b = "))
print("Лице:", shapes.rectangle.area(a, b), " Обиколка:", shapes.rectangle.perimeter(a, b))

print("Триъгълник")
a = float(input("a = "))
b = float(input("b = "))
c = float(input("c = "))
if a + b > c and a + c > b and b + c > a:
    print("Лице:", round(shapes.triangle.area(a, b, c), 2), " Обиколка:", shapes.triangle.perimeter(a, b, c))
else:
    print("Такъв триъгълник не съществува!")

print("Кръг")
r = float(input("r = "))
print("Лице:", round(shapes.circle.area(r), 2), " Обиколка:", round(shapes.circle.perimeter(r), 2))
