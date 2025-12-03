"""
Пакет структур данных для обработки и хранения информации.
"""

from .date import Date
from .fio import FIO
from .data_line import DataLine
from .parser import parse_line_to_dataline

__all__ = ['Date', 'FIO', 'DataLine', 'parse_line_to_dataline']
