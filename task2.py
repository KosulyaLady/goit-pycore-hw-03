import random

def get_numbers_ticket(min: int, max: int, quantity: int) -> list[int]:
    """
    Генерує відсортований список унікальних випадкових чисел для лотереї.

    :param min: Мінімальне можливе число (не менше 1)
    :param max: Максимальне можливе число (не більше 1000)
    :param quantity: Кількість чисел, які потрібно вибрати
    :return: Відсортований список унікальних випадкових чисел або порожній список при неправильних параметрах
    """

    # Перевірка коректності вхідних даних
    if min < 1 or max > 1000 or min > max or quantity < 1 or quantity > (max - min + 1):
        return []

    # Генеруємо унікальні числа
    numbers = random.sample(range(min, max + 1), quantity)

    # Повертаємо відсортований список
    return sorted(numbers)


# Приклади тестів
if __name__ == "__main__":
    print(get_numbers_ticket(1, 49, 6))    # Коректний приклад
    print(get_numbers_ticket(10, 20, 5))   # Інший коректний приклад
    print(get_numbers_ticket(1, 5, 10))    # quantity > range → []
    print(get_numbers_ticket(0, 50, 6))    # некоректний min → []
    print(get_numbers_ticket(1, 2000, 6))  # некоректний max → []
