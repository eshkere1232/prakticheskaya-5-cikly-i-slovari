def task_1():
    grades = {'Анна': 5, 'Олег': 4, 'Ира': 5}
    print(grades['Олег'])


def task_2():
    grades = {'Анна': 5, 'Олег': 4, 'Ира': 5}
    grades['Павел'] = 3
    grades['Олег'] = 5
    del grades['Ира']
    print(grades)


def task_3():
    grades = {'Анна': 5, 'Олег': 4}
    name = input('Имя: ')
    print(grades.get(name, 'Нет такого ключа'))


def task_4():
    grades = {'Анна': 5, 'Олег': 4}
    print('Ключи:', list(grades.keys()))
    print('Значения:', list(grades.values()))
    print('Количество:', len(grades))


def task_5():
    prices = {'хлеб': 60, 'молоко': 110, 'сыр': 250}
    for item, price in prices.items():
        print(item, price)


def task_6():
    prices = {'хлеб': 60, 'молоко': 110, 'сыр': 250}
    print('Сумма:', sum(prices.values()))
    print('Самый дорогой:', max(prices, key=prices.get))


def task_7():
    text = input('Строка: ')
    counts = {}
    for symbol in text:
        counts[symbol] = counts.get(symbol, 0) + 1
    print(counts)


def task_8():
    words = input('Слова через пробел: ').split()
    if not words:
        print('Нет слов')
        return
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    print(counts)
    print('Чаще всего:', max(counts, key=counts.get))


def task_9():
    numbers = {'один': 1, 'два': 2, 'три': 3}
    reversed_dict = {value: key for key, value in numbers.items()}
    print(reversed_dict)


def task_10():
    countries = ['Россия', 'Франция', 'Япония']
    capitals = ['Москва', 'Париж', 'Токио']
    country_capitals = dict(zip(countries, capitals))
    country = input('Страна: ')
    print(country_capitals.get(country, 'Нет такой страны'))


tasks = {str(i): globals()[f'task_{i}'] for i in range(1, 11)}

if __name__ == '__main__':
    task = input('Номер задания от 1 до 10: ').strip()
    if task in tasks:
        tasks[task]()
    else:
        print('Такого задания нет')
