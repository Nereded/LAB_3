"""
Модуль поиска с барьером для нахождения первого вхождения ключа.
"""

from typing import Optional, Tuple, List
from structures.data_line import DataLine
from structures.date import Date
from structures.fio import FIO


def barrier_search_first(data: List[DataLine], key: int, n: int) -> Tuple[Optional[int], int]:
    """
    Выполняет поиск с барьером первого вхождения ключа.

    Args:
        data (List[DataLine]): Массив объектов DataLine
        key (int): Значение ключа для поиска
        n (int): Количество элементов массива для обработки

    Returns:
        Tuple[Optional[int], int]: Кортеж из номера строки и количества шагов
    """

    steps = 0
    actual_n = min(n, len(data))

    if actual_n == 0:
        return None, steps

    barrier_index = actual_n
    original_value = None
    temp_element_added = False

    if barrier_index < len(data):
        original_value = data[barrier_index].request_number
        data[barrier_index].request_number = key
    else:
        data.append(DataLine(Date(1, 1, 1), FIO("", "", ""), key, -1))
        barrier_index = len(data) - 1
        temp_element_added = True

    i = 0
    steps += 1
    while data[i].request_number != key:
        i += 1
        steps += 1

    if original_value is not None:
        data[barrier_index].request_number = original_value
    elif temp_element_added:
        data.pop()

    if i < actual_n:
        return data[i].original_index, steps
    else:
        return None, steps
