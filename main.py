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


def create_array():
    pass


def show_array():
    pass


def run_functions():
    pass


def main():
    while True:
        print("\n=== МЕНЮ ===")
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
        else:
            print("Неверный пункт.")


if __name__ == "__main__":
    main()