from datetime import datetime, date, timedelta


def _get_upcoming_birthdays_with_today(users, today: date):
    """
    Внутрішня функція для тестування на фіксовану дату `today`.
    Реалізує всю логіку завдання.
    """
    limit = today + timedelta(days=7)
    result = []

    for user in users:
        # безпечний парсинг полів
        try:
            name = user["name"]
            bday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        except (KeyError, ValueError):
            # пропускаємо некоректні записи
            continue

        # Дата ДН у поточному році (з урахуванням 29.02)
        year = today.year
        try:
            candidate = bday.replace(year=year)
        except ValueError:
            # якщо 29.02 у невисокосний рік -> 28.02
            candidate = date(year, 2, 28)

        # якщо цього року вже минув — переносимо на наступний рік
        if candidate < today:
            year += 1
            try:
                candidate = bday.replace(year=year)
            except ValueError:
                candidate = date(year, 2, 28)

        # беремо лише ті, що потрапляють у проміжок [сьогодні; сьогодні+7]
        if today <= candidate <= limit:
            # переносимо привітання, якщо вихідні
            if candidate.weekday() == 5:      # субота
                candidate += timedelta(days=2)
            elif candidate.weekday() == 6:    # неділя
                candidate += timedelta(days=1)

            result.append({
                "name": name,
                "congratulation_date": candidate.strftime("%Y.%m.%d")
            })

    return result


def get_upcoming_birthdays(users):
    """
    Повертає список привітань на 7 днів уперед (включно з сьогодні).
    Якщо день народження на вихідних — переносимо привітання на понеділок.

    users: [{"name": str, "birthday": "YYYY.MM.DD"}, ...]
    return: [{"name": str, "congratulation_date": "YYYY.MM.DD"}, ...]
    """
    return _get_upcoming_birthdays_with_today(users, date.today())


if __name__ == "__main__":
    # Приклад із завдання (перевірка на фіксовану дату 2024-01-22)
    users = [
        {"name": "John Doe",  "birthday": "1985.01.23"},
        {"name": "Jane Smith","birthday": "1990.01.27"},
    ]

    test_today = date(2024, 1, 22)
    print(_get_upcoming_birthdays_with_today(users, test_today))
    # Очікуване (як у завданні):
    # [
    #   {'name': 'John Doe',  'congratulation_date': '2024.01.23'},
    #   {'name': 'Jane Smith','congratulation_date': '2024.01.29'}
    # ]

    # Звичайний запуск на "сьогодні":
    # print(get_upcoming_birthdays(users))
