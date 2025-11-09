from datetime import datetime


def get_days_from_today(date: str) -> int:
    """
    Повертає кількість днів між поточною датою та датою, переданою у форматі 'YYYY-MM-DD'.

    :param date: Рядок у форматі 'РРРР-ММ-ДД'
    :return: Ціле число (може бути від'ємним, якщо дата у майбутньому)
    """
    try:
        target_date = datetime.strptime(date, "%Y-%m-%d").date()
        today = datetime.today().date()
        delta = today - target_date
        return delta.days
    except ValueError:
        print(" Неправильний формат дати. Використовуйте 'YYYY-MM-DD'.")
        return None


# Приклади тесту
if __name__ == "__main__":
    print(get_days_from_today("2020-10-09"))  # приклад минулої дати
    print(get_days_from_today("2030-05-01"))  # приклад майбутньої дати
    print(get_days_from_today("wrong-date"))  # приклад з помилкою
