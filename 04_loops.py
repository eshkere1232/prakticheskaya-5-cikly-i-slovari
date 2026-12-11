import random


def for_1():
    for number in range(1, 11):
        print(number)


def for_2():
    for number in range(2, 51, 2):
        print(number)


def for_3():
    for number in range(10, 0, -1):
        print(number)


def for_4():
    n = int(input('n: '))
    total = 0
    for number in range(1, n + 1):
        total += number
    print(total)


def for_5():
    n = int(input('n: '))
    if n < 0:
        print('Факториал отрицательного числа не определён')
        return
    result = 1
    for number in range(1, n + 1):
        result *= number
    print(result)


def for_6():
    n = int(input('n: '))
    for number in range(1, 11):
        print(n, '*', number, '=', n * number)


def for_7():
    numbers = [-2, 5, 0, 3, -1]
    count = 0
    for number in numbers:
        if number > 0:
            count += 1
    print(count)


def for_8():
    text = input('Строка: ').lower()
    count = 0
    for symbol in text:
        if symbol in 'аеёиоуыэюяaeiou':
            count += 1
    print(count)


def for_9():
    numbers = [4, 9, 1, 7]
    largest = numbers[0]
    for number in numbers[1:]:
        if number > largest:
            largest = number
    print(largest)


def for_10():
    for row in range(1, 10):
        for column in range(1, 10):
            print(f'{row * column:3}', end=' ')
        print()


def while_1():
    number = 1
    while number <= 10:
        print(number)
        number += 1


def while_2():
    total = 0
    while True:
        number = int(input('Число (0 — конец): '))
        if number == 0:
            break
        total += number
    print(total)


def while_3():
    number = int(input('Натуральное число: '))
    if number < 1:
        print('Нужно натуральное число')
        return
    count = 0
    while number:
        count += 1
        number //= 10
    print(count)


def while_4():
    number = int(input('Натуральное число: '))
    if number < 1:
        print('Нужно натуральное число')
        return
    total = 0
    while number:
        total += number % 10
        number //= 10
    print(total)


def while_5():
    number = int(input('Натуральное число: '))
    if number < 1:
        print('Нужно натуральное число')
        return
    reversed_number = 0
    while number:
        reversed_number = reversed_number * 10 + number % 10
        number //= 10
    print(reversed_number)


def while_6():
    n = int(input('n: '))
    number = 1
    while number <= n:
        print(number)
        number *= 2


def while_7():
    password = 'python123'
    while input('Пароль: ') != password:
        print('Неверный пароль')
    print('Пароль верный')


def while_8():
    first = int(input('Первое натуральное число: '))
    second = int(input('Второе натуральное число: '))
    if first < 1 or second < 1:
        print('Нужны натуральные числа')
        return
    while second:
        first, second = second, first % second
    print(first)


def while_9():
    n = int(input('n: '))
    first, second = 0, 1
    while first <= n:
        print(first)
        first, second = second, first + second


def while_10():
    secret = random.randint(1, 100)
    attempts = 0
    while True:
        guess = int(input('Угадайте число от 1 до 100: '))
        attempts += 1
        if guess == secret:
            print('Верно. Попыток:', attempts)
            break
        print('Больше' if guess < secret else 'Меньше')


tasks = {**{f'for {i}': globals()[f'for_{i}'] for i in range(1, 11)},
         **{f'while {i}': globals()[f'while_{i}'] for i in range(1, 11)}}

if __name__ == '__main__':
    print('Введите раздел и номер, например: for 1 или while 5')
    task = input('Задание: ').strip().lower()
    if task in tasks:
        try:
            tasks[task]()
        except ValueError:
            print('Ошибка: нужно ввести число')
    else:
        print('Такого задания нет')
