"""
Модуль для хранения строки данных с номером заявки.
"""

from dataclasses import dataclass
from typing import Any
from .date import Date
from .fio import FIO


@dataclass
class DataLine:
    """Класс для представления строки данных с датой, ФИО и номером заявки."""

    date: Date
    fio: FIO
    request_number: int
    original_index: int

    def __eq__(self, other: Any) -> bool:
        """
        Проверяет равенство двух объектов DataLine по номеру заявки.

        Args:
            other (Any): Объект для сравнения

        Returns:
            bool: True если номера заявок равны, иначе False
        """
        if not isinstance(other, DataLine):
            return NotImplemented
        return self.request_number == other.request_number

    def __lt__(self, other: Any) -> bool:
        """
        Проверяет, меньше ли номер заявки текущего объекта.

        Args:
            other (Any): Объект для сравнения

        Returns:
            bool: True если номер заявки текущего объекта меньше, иначе False
        """
        if not isinstance(other, DataLine):
            return NotImplemented
        return self.request_number < other.request_number

    def __le__(self, other: Any) -> bool:
        """
        Проверяет, меньше или равен номер заявки текущего объекта.

        Args:
            other (Any): Объект для сравнения

        Returns:
            bool: True если номер заявки текущего объекта меньше или равен, иначе False
        """
        if not isinstance(other, DataLine):
            return NotImplemented
        return self.request_number <= other.request_number

    def __gt__(self, other: Any) -> bool:
        """
        Проверяет, больше ли номер заявки текущего объекта.

        Args:
            other (Any): Объект для сравнения

        Returns:
            bool: True если номер заявки текущего объекта больше, иначе False
        """
        if not isinstance(other, DataLine):
            return NotImplemented
        return self.request_number > other.request_number

    def __ge__(self, other: Any) -> bool:
        """
        Проверяет, больше или равен номер заявки текущего объекта.

        Args:
            other (Any): Объект для сравнения

        Returns:
            bool: True если номер заявки текущего объекта больше или равен, иначе False
        """
        if not isinstance(other, DataLine):
            return NotImplemented
        return self.request_number >= other.request_number

    def __str__(self) -> str:
        """
        Возвращает строковое представление объекта DataLine.

        Returns:
            str: Строковое представление объекта
        """
        return f"{self.date} {self.fio} {self.request_number} [{self.original_index}]"

    def __repr__(self) -> str:
        """
        Возвращает официальное строковое представление для отладки.

        Returns:
            str: Строковое представление для отладки
        """
        return (f"DataLine(date={repr(self.date)}, fio={repr(self.fio)}, request_number={self.request_number},"
                f" original_index={self.original_index})")
