# Импортируем функции сразу из обоих наших модулей
from geometry import s_circle, s_rect, s_tri
from powers import p_iter, p_rec

while True:
    print("\n--- ГЛАВНОЕ МЕНЮ ---")
    print("1. Площадь круга")
    print("2. Площадь прямоугольника")
    print("3. Площадь треугольника")
    print("4. Возвести число в степень (рекурсия и цикл)")
    print("0. Выход")

    c = input("Выбери пункт меню: ")

    if c == "0":
        print("Выход из программы.")
        break
    elif c == "1":
        r = float(input("Введи радиус: "))
        print("Площадь круга:", round(s_circle(r), 2))
    elif c == "2":
        a = float(input("Введи сторону a: "))
        b = float(input("Введи сторону b: "))
        print("Площадь прямоугольника:", round(s_rect(a, b), 2))
    elif c == "3":
        a = float(input("Введи основание: "))
        h = float(input("Введи высоту: "))
        print("Площадь треугольника:", round(s_tri(a, h), 2))
    elif c == "4":
        a = float(input("Введи число: "))
        n = int(input("Введи степень (целое число): "))
        print("Результат (рекурсия):", p_rec(a, n))
        print("Результат (цикл):    ", p_iter(a, n))
    else:
        print("Ошибка: такого пункта нет в меню.")
