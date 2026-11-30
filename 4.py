"""
Задача: Реализовать рекурсивные функции: Сумма цифр числа,переворот строки,
проверка палиндрома,бинарный поиск
"""

def s_dig(n: int) -> int:
    """Рекурсивно вычисляет сумму цифр числа n."""
    # Базовый случай: осталась одна цифра
    if n < 10:
        return n
    return n % 10 + s_dig(n // 10)
def rev(s: str) -> str:
    """Рекурсивно переворачивает строку s."""
    # Базовый случай: пустая строка или из одного символа
    if len(s) <= 1:
        return s
    return rev(s[1:]) + s[0]
def is_pal(s: str) -> bool:
    """Рекурсивно проверяет, является ли строка s палиндромом."""
    if len(s) <= 1:
        return True
    # Если крайние символы не совпадают, это не палиндром
    if s[0] != s[-1]:
        return False
    return is_pal(s[1:-1])
def b_search(a: list[int], t: int, l: int = 0, h: int | None = None) -> int:
    """Рекурсивный бинарный поиск элемента t в отсортированном списке a."""
    if h is None:
        h = len(a) - 1
    # Базовый случай: границы пересеклись, элемент не найден
    if l > h:
        return -1
    m = (l + h) // 2  # Середина текущего отрезка
    if a[m] == t:
        return m
    elif a[m] < t:
        return b_search(a, t, m + 1, h)
    else:
        return b_search(a, t, l, m - 1)
print("Сумма цифр 12345:", s_dig(12345))
print("Переворот 'Python':", rev("Python"))
print("Палиндром 'racecar':", is_pal("racecar"))
print("Индекс 3 в [1,2,3,4,5]:", b_search([1, 2, 3, 4, 5], 3))
