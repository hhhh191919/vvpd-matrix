"""Практическая работа № 4. Работа с ветками в Git.

Программа работы с двумерным массивом: размер, создание, просмотр и
функции а-ж. Вариант 10.
"""
import random
import sys

MIN_SIZE, MAX_SIZE = 1, 10
MAX_VALUE = 100
VERSION = '1.0'

matrix = []
rows = 0
cols = 0


def read_line(prompt):
    """Печатает приглашение и возвращает введённую строку.

    При запуске с перенаправлённым вводом ответ дублируется на экран,
    чтобы стенограмма совпадала с работой в консоли.
    """
    print(prompt, end='')
    value = input().strip()
    if not sys.stdin.isatty():
        print(value)
    return value


def read_int(prompt, low, high):
    """Читает целое число в диапазоне, повторяя ввод при ошибке."""
    while True:
        try:
            value = int(read_line(prompt))
        except ValueError:
            print('  Ошибка: требуется целое число.')
            continue
        if low <= value <= high:
            return value
        print('  Ошибка: допустимы значения от %d до %d.' % (low, high))


def input_size():
    """Пункт 1. Ввод размера массива."""
    global rows, cols, matrix
    print('\n=== 1. Ввод размера массива ===')
    rows = read_int('Количество строк (1-10): ', MIN_SIZE, MAX_SIZE)
    cols = read_int('Количество столбцов (1-10): ', MIN_SIZE, MAX_SIZE)
    matrix = [[0] * cols for _ in range(rows)]
    print('  Размер массива: %d x %d.' % (rows, cols))


def fill_manual():
    """Ручной ввод: подсказка показывает индекс очередного элемента."""
    print('  Введите элементы построчно.')
    for i in range(rows):
        for j in range(cols):
            matrix[i][j] = read_int('    a[%d][%d] = ' % (i, j), -999, 999)


def fill_random():
    """Автоматическое заполнение целыми числами от 0 до 100 включительно."""
    for i in range(rows):
        for j in range(cols):
            matrix[i][j] = random.randint(0, MAX_VALUE)


def create_array():
    """Пункт 2. Создание массива: вручную, автоматически или назад."""
    print('\n=== 2. Создание массива ===')
    if not matrix:
        print('  Сначала задайте размер массива в пункте 1.')
        return
    print('  1 - вручную')
    print('  2 - автоматически')
    print('  0 - назад')
    choice = read_int('Выбор: ', 0, 2)
    if choice == 1:
        fill_manual()
        print('  Массив заполнен вручную.')
    elif choice == 2:
        fill_random()
        print('  Массив заполнен случайными числами от 0 до 100.')
    else:
        print('  Возврат в главное меню.')


def print_matrix():
    """Печать массива с номерами строк и столбцов."""
    width = max(len(str(v)) for row in matrix for v in row)
    print('      ' + ''.join('%*d' % (width + 2, j) for j in range(cols)))
    for i, row in enumerate(matrix):
        print('  [%d] ' % i + ''.join('%*d' % (width + 2, v) for v in row))


def view_array():
    """Пункт 3. Просмотр созданного массива."""
    print('\n=== 3. Просмотр массива ===')
    if not matrix:
        print('  Массив не создан.')
        return
    print('  Размер: %d x %d' % (rows, cols))
    print_matrix()


def func_sum():
    """Функция а: сумма элементов и среднее арифметическое."""
    total = sum(sum(row) for row in matrix)
    print('  Сумма элементов: %d' % total)
    print('  Среднее арифметическое: %.2f' % (total / (rows * cols)))


def func_minmax():
    """Функция б: максимум и минимум с индексами первого вхождения."""
    big = small = matrix[0][0]
    big_pos = small_pos = (0, 0)
    for i in range(rows):
        for j in range(cols):
            value = matrix[i][j]
            if value > big:
                big, big_pos = value, (i, j)
            if value < small:
                small, small_pos = value, (i, j)
    print('  Максимум: %d в позиции a[%d][%d]' % (big, *big_pos))
    print('  Минимум: %d в позиции a[%d][%d]' % (small, *small_pos))


def func_rows():
    """Функция в: суммы элементов по строкам и столбцам."""
    for i in range(rows):
        print('  Сумма строки %d: %d' % (i, sum(matrix[i])))
    for j in range(cols):
        print('  Сумма столбца %d: %d' % (j, sum(matrix[i][j] for i in range(rows))))


def func_transpose():
    """Функция г: транспонирование массива."""
    global matrix, rows, cols
    matrix = [[matrix[i][j] for i in range(rows)] for j in range(cols)]
    rows, cols = cols, rows
    print('  Массив транспонирован, новый размер: %d x %d.' % (rows, cols))
    print_matrix()


def func_sort():
    """Функция д: сортировка элементов каждой строки по возрастанию."""
    for row in matrix:
        row.sort()
    print('  Строки отсортированы по возрастанию.')
    print_matrix()


def func_find():
    """Функция е: поиск значения и вывод всех его позиций."""
    target = read_int('  Значение для поиска: ', -999, 999)
    found = [(i, j) for i in range(rows) for j in range(cols)
             if matrix[i][j] == target]
    if not found:
        print('  Значение %d в массиве не встречается.' % target)
        return
    print('  Значение %d найдено, количество: %d.' % (target, len(found)))
    for i, j in found:
        print('    строка %d, столбец %d' % (i, j))

def func_diagonals():
    """Функция ж: суммы главной и побочной диагоналей."""
    n = min(rows, cols)
    if n == 0:
        print('  Матрица пуста.')
        return
    sum_main = sum(matrix[i][i] for i in range(n))
    sum_side = sum(matrix[i][cols - 1 - i] for i in range(n))
    print('  Сумма главной диагонали: %d' % sum_main)
    print('  Сумма побочной диагонали: %d' % sum_side)


FUNCTIONS = [
    ('а', 'сумма элементов и среднее арифметическое', func_sum),
    ('б', 'максимум и минимум с индексами', func_minmax),
    ('в', 'суммы по строкам и столбцам', func_rows),
    ('г', 'транспонирование массива', func_transpose),
    ('д', 'сортировка строк', func_sort),
    ('е', 'поиск значения в массиве', func_find),
    ('ж', 'суммы главной и побочной диагоналей', func_diagonals)
]


def functions_menu():
    """Пункт 4. Выполнение функций: подменю а-д и возврат назад."""
    while True:
        print('\n=== 4. Выполнение функций ===')
        for key, title, _ in FUNCTIONS:
            print('  %s) %s' % (key, title))
        print('  н) назад')
        choice = read_line('Выбор: ').lower()
        if choice in ('н', '0', ''):
            return
        for key, title, handler in FUNCTIONS:
            if choice == key:
                if not matrix:
                    print('  Массив не создан.')
                else:
                    print('\n  --- %s) %s ---' % (key, title))
                    handler()
                break
        else:
            print('  Ошибка: неизвестный пункт меню.')


def show_help():
    """Справка по работе с программой."""
    print('\n=== Справка ===')
    print('  1 - задать число строк и столбцов (от 1 до 10).')
    print('  2 - заполнить массив вручную или случайными числами 0-100.')
    print('  3 - вывести массив на экран.')
    print('  4 - открыть подменю функций а-д.')
    print('  Функция г меняет размер массива: строки и столбцы меняются местами.')


def ask_exit():
    """Подтверждение выхода из программы."""
    return read_line('Завершить работу? (д/н): ').lower() in ('д', 'y', 'да', 'yes')


ACTIONS = [
    ('1', 'ввод размера массива', input_size),
    ('2', 'создание массива', create_array),
    ('3', 'просмотр массива', view_array),
    ('4', 'выполнение функций', functions_menu),
    ('5', 'выход', ask_exit),
    ('6', 'справка', show_help),
]


def main():
    """Главное меню программы."""
    while True:
        print('\n=== Двумерный массив, вариант 10 ===')
        for key, title, _ in ACTIONS:
            print('  %s - %s' % (key, title))
        choice = read_line('Выбор: ')
        for key, title, handler in ACTIONS:
            if choice != key:
                continue
            if handler is None:
                print('Завершение работы.')
                return
            if handler():
                return
            break
        else:
            print('  Ошибка: неизвестный пункт меню.')

    return


if __name__ == '__main__':
    main()
