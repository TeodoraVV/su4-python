import timeconv

x = float(input("Стойност: "))
unit = input("Единица (s, min, h, d): ")

# 1) превръщаме всичко в секунди
if unit == "s":
    sec = timeconv.seconds.to_seconds(x)
elif unit == "min":
    sec = timeconv.minutes.to_seconds(x)
elif unit == "h":
    sec = timeconv.hours.to_seconds(x)
elif unit == "d":
    sec = timeconv.days.to_seconds(x)
else:
    print("Непозната единица!")
    exit()

# 2) от секунди – във всички единици
print("Секунди:", timeconv.seconds.from_seconds(sec))
print("Минути:", timeconv.minutes.from_seconds(sec))
print("Часове:", timeconv.hours.from_seconds(sec))
print("Денонощия:", timeconv.days.from_seconds(sec))
