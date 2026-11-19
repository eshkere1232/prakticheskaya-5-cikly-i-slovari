"""Практическая работа №5: цикл for и словари."""


def read_number():
    while True:
        try:
            number = int(input("Введите целое неотрицательное число n: "))
            if number >= 0:
                return number
            print("Число должно быть неотрицательным.")
        except ValueError:
            print("Нужно ввести целое число.")


def for_tasks(n):
    print("\nЗАДАНИЯ С ЦИКЛОМ FOR")

    print("\n1. Числа от 1 до 10:")
    for number in range(1, 11):
        print(number, end=" ")
    print()

    print("\n2. Чётные числа от 2 до 50:")
    for number in range(2, 51, 2):
        print(number, end=" ")
    print()

    print("\n3. Числа от 10 до 1:")
    for number in range(10, 0, -1):
        print(number, end=" ")
    print()

    total = 0
    for number in range(1, n + 1):
        total += number
    print(f"\n4. Сумма чисел от 1 до {n}: {total}")

    factorial = 1
    for number in range(1, n + 1):
        factorial *= number
    print(f"\n5. Факториал {n}: {factorial}")

    print(f"\n6. Таблица умножения на {n}:")
    for number in range(1, 11):
        print(f"{n} * {number} = {n * number}")

    numbers = [-4, 7, 0, 12, -1, 3]
    positive_count = 0
    for number in numbers:
        if number > 0:
            positive_count += 1
    print(f"\n7. Положительных чисел в {numbers}: {positive_count}")

    text = "Привет, как дела?"
    vowels = "аеёиоуыэюя"
    vowel_count = 0
    for letter in text.lower():
        if letter in vowels:
            vowel_count += 1
    print(f"\n8. Гласных в строке «{text}»: {vowel_count}")

    largest = numbers[0]
    for number in numbers[1:]:
        if number > largest:
            largest = number
    print(f"\n9. Наибольшее число в {numbers}: {largest}")

    print("\n10. Квадрат таблицы умножения от 1 до 9:")
    for row in range(1, 10):
        for column in range(1, 10):
            print(f"{row * column:3}", end="")
        print()


def dictionary_tasks():
    print("\nЗАДАНИЯ СО СЛОВАРЯМИ")

    grades = {"Аня": 5, "Борис": 4, "Вера": 5}
    print(f"\n1. Оценка Ани: {grades['Аня']}")

    pupils = grades.copy()
    pupils["Глеб"] = 3
    pupils["Борис"] = 5
    del pupils["Вера"]
    print(f"\n2. Словарь после добавления, изменения и удаления: {pupils}")

    key = "Дина"
    print(f"\n3. Значение по ключу «{key}»: {grades.get(key, 'Нет такого ключа')}")

    print(f"\n4. Ключи: {list(grades.keys())}")
    print(f"   Значения: {list(grades.values())}")
    print(f"   Количество пар: {len(grades)}")

    prices = {"хлеб": 60, "молоко": 95, "сыр": 230}
    print("\n5. Товары и цены:")
    for product, price in prices.items():
        print(f"{product}: {price} руб.")

    total_price = 0
    most_expensive = None
    for product, price in prices.items():
        total_price += price
        if most_expensive is None or price > prices[most_expensive]:
            most_expensive = product
    print(f"\n6. Сумма цен: {total_price} руб.")
    print(f"   Самый дорогой товар: {most_expensive}")

    text = "привет, мир!"
    characters = {}
    for symbol in text:
        characters[symbol] = characters.get(symbol, 0) + 1
    print(f"\n7. Количество каждого символа в «{text}»: {characters}")

    phrase = "кот любит сон а пёс любит кота"
    words = {}
    for word in phrase.split():
        words[word] = words.get(word, 0) + 1
    most_frequent = None
    for word in words:
        if most_frequent is None or words[word] > words[most_frequent]:
            most_frequent = word
    print(f"\n8. Частота слов: {words}")
    print(f"   Самое частое слово: {most_frequent}")

    codes = {"красный": 1, "зелёный": 2, "синий": 3}
    reversed_codes = {}
    for name, code in codes.items():
        reversed_codes[code] = name
    print(f"\n9. Словарь с обменом ключей и значений: {reversed_codes}")

    countries = ["Россия", "Франция", "Япония"]
    capitals = ["Москва", "Париж", "Токио"]
    country_capitals = dict(zip(countries, capitals))
    country = input("\n10. Введите страну (Россия, Франция, Япония): ").strip()
    print("Столица:", country_capitals.get(country, "Нет такой страны"))


def main():
    print("Практическая работа №5")
    n = read_number()
    for_tasks(n)
    dictionary_tasks()


if __name__ == "__main__":
    main()
