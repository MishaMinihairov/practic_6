import numpy as np

def input_number(prompt, kind=int):
    while True:
        try:
            return kind(input(prompt).replace(",", "."))
        except ValueError:
            print("Ошибка: введите число.")


def set_size():
    global rows, cols, array
    rows = 0
    cols = 0
    while rows < 1:
        rows = input_number("Количество элементов по высоте (строк): ")
    while cols < 1:
        cols = input_number("Количество элементов по ширине (столбцов): ")
    array = None
    print(f"Размер установлен: {rows} x {cols}")


def create_manual():
    global array
    array = np.zeros((rows, cols))
    for i in range(rows):
        for j in range(cols):
            array[i, j] = input_number(f"Элемент [{i}][{j}]: ", float)
    print("Массив создан.")


def create_auto():
    global array
    array = np.random.randint(0, 101, size=(rows, cols)).astype(float)
    print("Массив создан.")


def create_array():
    if rows == 0:
        print("Сначала задайте размер (пункт 1).")
        return
    while True:
        print("\n1. Вручную\n2. Автоматически\n3. Назад")
        c = input("Выбор: ")
        if c == "1":
            create_manual()
        elif c == "2":
            create_auto()
        elif c == "3":
            return
        else:
            print("Неверный пункт.")


def show_array():
    if array is None:
        print("Массив не создан.")
        return
    print(array)


def func_a(a):
    """Задание 14: деление на наибольший по модулю элемент."""
    m = a.flat[np.abs(a).argmax()]
    if m == 0:
        return "Все элементы равны нулю, деление невозможно."
    return a / m


def func_b(a):
    """Задание 17: сортировка каждого столбца по возрастанию."""
    return np.sort(a, axis=0)

def func_c(a):
    """Задание 18: поменять местами первую и последнюю строки."""
    b = a.copy()
    b[[0, -1]] = b[[-1, 0]]
    return b

def func_d(a):
    """Задание 21: столбец с наибольшей суммой элементов."""
    sums = a.sum(axis=0)
    j = int(sums.argmax())
    return f"Столбец с наибольшей суммой: {j} (сумма = {sums[j]})"

def func_e(a):
    """Задание 24: индексы максимального элемента."""
    i, j = np.unravel_index(a.argmax(), a.shape)
    return f"Максимум {a[i, j]}: строка {i}, столбец {j}"

FUNCS = {
    "а": ("Деление всех элементов на наибольший по модулю", func_a),
    "б": ("Сортировка каждого столбца по возрастанию", func_b),
    "в": ("Поменять местами первую и последнюю строки", func_c),
    "г": ("Найти столбец с наибольшей суммой элементов", func_d),
    "д": ("Найти строку и столбец максимального элемента", func_e),
}


def run_functions():
    if array is None:
        print("Массив не создан.")
        return
    while True:
        print()
        for key, (title, _) in FUNCS.items():
            print(f"{key}) {title}")
        print("е) Назад")
        c = input("Выбор: ").strip().lower()
        if c == "е":
            return
        if c in FUNCS:
            print(FUNCS[c][1](array))
        else:
            print("Неверный пункт.")


def main():
    while True:
        print("\n=== ГЛАВНОЕ МЕНЮ ===")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр массива")
        print("4. Выполнение функций")
        print("5. Выход")
        c = input("Выбор: ")
        if c == "1":
            set_size()
        elif c == "2":
            create_array()
        elif c == "3":
            show_array()
        elif c == "4":
            run_functions()
        elif c == "5":
            print("Выход.")
            break
        else:
            print("Неверный пункт.")


if __name__ == "__main__":
    main()