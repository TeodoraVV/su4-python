import temperature

t = float(input("Температура: "))
unit = input("В какво е въведена (C, F, K): ")

if unit == "C":
    print("Фаренхайт:", round(temperature.celsius.to_fahrenheit(t), 2))
    print("Келвин:", round(temperature.celsius.to_kelvin(t), 2))
elif unit == "F":
    print("Целзий:", round(temperature.fahrenheit.to_celsius(t), 2))
    print("Келвин:", round(temperature.fahrenheit.to_kelvin(t), 2))
elif unit == "K":
    print("Целзий:", round(temperature.kelvin.to_celsius(t), 2))
    print("Фаренхайт:", round(temperature.kelvin.to_fahrenheit(t), 2))
else:
    print("Непозната единица!")
