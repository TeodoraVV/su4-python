import motion

print("1 - скорост, 2 - път, 3 - време")
choice = input("Избор: ")

if choice == "1":
    s = float(input("Път s (км): "))
    t = float(input("Време t (ч): "))
    if t == 0:
        print("Грешка: времето не може да е 0!")
    else:
        print("Скорост v =", motion.speed(s, t), "км/ч")
elif choice == "2":
    v = float(input("Скорост v (км/ч): "))
    t = float(input("Време t (ч): "))
    print("Път s =", motion.distance(v, t), "км")
elif choice == "3":
    s = float(input("Път s (км): "))
    v = float(input("Скорост v (км/ч): "))
    if v == 0:
        print("Грешка: скоростта не може да е 0!")
    else:
        print("Време t =", motion.duration(s, v), "ч")
else:
    print("Невалиден избор!")
