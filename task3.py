import re


def normalize_phone(phone_number: str) -> str:
    """
    Нормалізує телефонний номер до формату +380XXXXXXXXX.

    :param phone_number: Номер телефону у довільному форматі.
    :return: Нормалізований номер телефону у форматі +380XXXXXXXXX.
    """

    # Видаляємо всі символи, крім цифр і +
    cleaned = re.sub(r"[^\d+]", "", phone_number)

    # Якщо номер вже починається з +380 — все добре
    if cleaned.startswith("+380"):
        return cleaned

    # Якщо номер починається з 380 (без +) — додаємо "+"
    if cleaned.startswith("380"):
        return "+" + cleaned

    # Якщо номер починається з 0 — забираємо 0, додаємо +38
    if cleaned.startswith("0"):
        return "+38" + cleaned

    # Якщо просто цифри без коду — додаємо +38
    return "+38" + cleaned


# Приклади тесту
if __name__ == "__main__":
    raw_numbers = [
        "067\t123 4567",
        "(095) 234-5678\n",
        "+380 44 123 4567",
        "380501234567",
        "    +38(050)123-32-34",
        "     0503451234",
        "(050)8889900",
        "38050-111-22-22",
        "38050 111 22 11   ",
    ]

    sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
    print("Нормалізовані номери телефонів для SMS-розсилки:", sanitized_numbers)
