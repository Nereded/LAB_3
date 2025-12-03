"""
Основной модуль программы для выполнения задания с поиском.
Осуществляет чтение данных из файла, сортировку по номеру заявки
и поиск заданного ключа двумя алгоритмами с выводом результатов сравнения.
"""

import time
from typing import List, Iterator
from structures import DataLine, parse_line_to_dataline
from searches.interpolation_search import interpolation_search_first
from searches.barrier_search import barrier_search_first
from sorts.heap_sort import heap_sort_by_request_number


def read_data_generator(filename: str) -> Iterator[DataLine]:
    """
    Генератор для построчного чтения данных из файла.

    Args:
        filename (str): Путь к входному файлу

    Yields:
        DataLine: Объект DataLine, созданный из строки файла
    """
    file = open(filename, 'r', encoding='utf-8')
    try:
        for idx, line in enumerate(file, 1):
            if line.strip():
                data_line = parse_line_to_dataline(line, idx)
                yield data_line
    finally:
        file.close()


def read_data_with_request_numbers(filename: str, n: int) -> List[DataLine]:
    """
    Читает данные из файла, ограничивая количество обрабатываемых строк.

    Args:
        filename (str): Путь к входному файлу
        n (int): Максимальное количество строк для чтения

    Returns:
        List[DataLine]: Список объектов DataLine
    """
    data = []
    generator = read_data_generator(filename)

    for i, item in enumerate(generator, 1):
        if i > n:
            break
        data.append(item)

    return data


def write_sorted_data_to_file(data: List[DataLine], filename: str) -> None:
    """
    Записывает отсортированные данные в файл.

    Args:
        data (List[DataLine]): Отсортированный список объектов DataLine
        filename (str): Путь к выходному файлу
    """
    file = open(filename, 'w', encoding='utf-8')
    try:
        for item in data:
            file.write(f"{item}\n")
    finally:
        file.close()


def main():
    """
    Основная функция программы для выполнения задания с поиском.
    """
    input_file = "input.txt"
    output_file = "sorted_output.txt"

    n = 0
    valid_n = False
    while not valid_n:
        try:
            n = int(input("Введите количество строк для обработки: "))
            if n >= 10:
                valid_n = True
            else:
                print("Количество строк должно быть не менее 10")
        except ValueError:
            print("Введите целое число")

    search_key = 0
    valid_key = False
    while not valid_key:
        try:
            search_key = int(input("Введите ключ поиска: "))
            valid_key = True
        except ValueError:
            print("Введите целое число")

    try:
        data = read_data_with_request_numbers(input_file, n)
    except FileNotFoundError:
        print(f"\nОшибка: файл {input_file} не найден")
        return
    except IOError as e:
        print(f"\nОшибка чтения файла: {e}")
        return

    print(f"Прочитано строк: {len(data)}")

    if not data:
        print("\nФайл пуст или содержит недостаточно данных")
        return

    print("\nВыполняется сортировка данных...")
    sorted_data = heap_sort_by_request_number(data.copy())
    write_sorted_data_to_file(sorted_data, output_file)

    print("\nИнтерполяционный поиск:")
    start_time = time.time()
    result_interpolation, steps_interpolation = interpolation_search_first(
        sorted_data, search_key, len(data)
    )
    interpolation_time = time.time() - start_time

    if result_interpolation is not None:
        print(f"  Найдено в строке: {result_interpolation}")
    else:
        print("  Ключ не найден")
    print(f"  Количество шагов: {steps_interpolation}")
    print(f"  Время поиска: {interpolation_time:.6f} секунд")

    print("\nПоиск с барьером:")
    start_time = time.time()
    result_barrier, steps_barrier = barrier_search_first(data, search_key, len(data))
    barrier_time = time.time() - start_time

    if result_barrier is not None:
        print(f"  Найдено в строке: {result_barrier}")
    else:
        print("  Ключ не найден")
    print(f"  Количество шагов: {steps_barrier}")
    print(f"  Время поиска: {barrier_time:.6f} секунд")


if __name__ == "__main__":
    main()
