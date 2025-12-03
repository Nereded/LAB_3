"""
Модуль интерполяционного поиска для нахождения первого вхождения ключа.
"""

from typing import Optional, Tuple, List
from structures.data_line import DataLine


def interpolation_search_first(data: List[DataLine], key: int, n: int) -> Tuple[Optional[int], int]:
    """
    Выполняет интерполяционный поиск первого вхождения ключа.

    Args:
        data (List[DataLine]): Отсортированный массив объектов DataLine
        key (int): Значение ключа для поиска
        n (int): Количество элементов массива для обработки

    Returns:
        Tuple[Optional[int], int]: Кортеж из номера строки и количества шагов
    """

    steps = 0
    left = 0
    right = min(n - 1, len(data) - 1)

    if right < 0:
        return None, steps

    steps += 1
    if key < data[left].request_number or key > data[right].request_number:
        return None, steps

    while left <= right and data[left].request_number <= key <= data[right].request_number:
        steps += 1

        if data[left].request_number == data[right].request_number:
            if data[left].request_number == key:
                first_index = left
                while first_index > 0 and data[first_index - 1].request_number == key:
                    first_index -= 1
                    steps += 1
                return data[first_index].original_index, steps
            return None, steps

        pos = left + ((key - data[left].request_number) * (right - left)) // (
                data[right].request_number - data[left].request_number
        )

        if pos < left:
            pos = left
        elif pos > right:
            pos = right

        steps += 1
        if data[pos].request_number == key:
            first_index = pos
            while first_index > 0 and data[first_index - 1].request_number == key:
                first_index -= 1
                steps += 1
            return data[first_index].original_index, steps
        elif data[pos].request_number < key:
            left = pos + 1
        else:
            right = pos - 1

    return None, steps
