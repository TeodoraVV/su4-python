import mathops

a = int(input("Число a: "))
n = int(input("Число n: "))

print(a, "на степен", n, "=", mathops.power(a, n))
print(str(n) + "-ти корен от", a, "=", mathops.root(a, n))
print("Абсолютна стойност на", a, "=", mathops.absolute(a))
print("Остатък от", a, "/", n, "=", mathops.remainder(a, n))
