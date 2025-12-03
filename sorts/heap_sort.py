"""
Модуль пирамидальной сортировки.
"""

from typing import List
from structures.data_line import DataLine


def heap_sort_by_request_number(arr: List[DataLine], n: int = None) -> List[DataLine]:
    """
    Выполняет пирамидальную сортировку массива по полю request_number.

    Args:
        arr (List[DataLine]): Массив объектов DataLine для сортировки
        n (int): Количество элементов для сортировки

    Returns:
        List[DataLine]: Отсортированный массив
    """

    if n is None:
        n = len(arr)
    elif n > len(arr):
        n = len(arr)

    for i in range(n // 2 - 1, -1, -1):
        _heapify(arr, n, i, _compare_by_request_number)

    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        _heapify(arr, i, 0, _compare_by_request_number)

    return arr


def _heapify(arr: List[DataLine], n: int, i: int, compare_func) -> None:
    """
    Преобразует поддерево с корнем в позиции i в кучу.

    Args:
        arr (List[DataLine]): Массив для преобразования
        n (int): Размер кучи
        i (int): Индекс корня поддерева
        compare_func: Функция сравнения двух элементов
    """
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and compare_func(arr[left], arr[largest]):
        largest = left

    if right < n and compare_func(arr[right], arr[largest]):
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        _heapify(arr, n, largest, compare_func)


def _compare_by_request_number(a: DataLine, b: DataLine) -> bool:
    """
    Сравнивает два объекта DataLine по полю request_number.

    Args:
        a (DataLine): Первый объект для сравнения
        b (DataLine): Второй объект для сравнения

    Returns:
        bool: True если a.request_number > b.request_number, иначе False
    """
    return a.request_number > b.request_number
