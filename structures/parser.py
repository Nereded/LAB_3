"""
Модуль для парсинга строк файла в объекты DataLine.
"""

from .date import Date
from .fio import FIO
from .data_line import DataLine


def parse_line_to_dataline(line: str, index: int) -> DataLine:
    """
    Преобразует строку из файла в объект DataLine.

    Args:
        line (str): Строка из файла
        index (int): Порядковый номер строки в исходном файле

    Returns:
        DataLine: Объект с распарсенными данными
    """
    parts = line.strip().split()
    date_str = parts[0]
    fio_parts = parts[1:4]
    request_number = int(parts[4]) if len(parts) > 4 else 0

    day, month, year = map(int, date_str.split('.'))
    date = Date(day, month, year)
    fio = FIO(fio_parts[0], fio_parts[1], fio_parts[2])

    return DataLine(date, fio, request_number, index)
