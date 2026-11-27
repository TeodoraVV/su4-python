import operations

a = int(input("Първо число: "))
b = int(input("Второ число: "))
c = int(input("Трето число: "))

print("Сума:", operations.suma(a, b, c))
print("Произведение:", operations.product(a, b, c))
print("Средноаритметично:", round(operations.average(a, b, c), 2))
print("Най-голямо:", operations.maximum(a, b, c))
print("Най-малко:", operations.minimum(a, b, c))
