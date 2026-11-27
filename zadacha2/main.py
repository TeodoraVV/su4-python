import length

x = float(input("Стойност: "))
unit = input("Единица (mm, cm, m, km): ")

# 1) превръщаме всичко в метри
if unit == "mm":
    m = length.millimeters.to_meters(x)
elif unit == "cm":
    m = length.centimeters.to_meters(x)
elif unit == "m":
    m = length.meters.to_meters(x)
elif unit == "km":
    m = length.kilometers.to_meters(x)
else:
    print("Непозната единица!")
    exit()

# 2) от метри – във всички единици
print("мм:", length.millimeters.from_meters(m))
print("см:", length.centimeters.from_meters(m))
print("м: ", length.meters.from_meters(m))
print("км:", length.kilometers.from_meters(m))
