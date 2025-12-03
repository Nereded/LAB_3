"""
Модуль для работы с датами.
"""

from dataclasses import dataclass
from typing import Any


@dataclass
class Date:
    """Класс для представления даты."""

    day: int
    month: int
    year: int

    def to_int(self) -> int:
        """
        Преобразует дату в целое число для сравнения.

        Returns:
            int: Числовое представление даты
        """
        return self.day + 40 * self.month + 500 * self.year

    def __eq__(self, other: Any) -> bool:
        """
        Проверяет равенство двух дат.

        Args:
            other (Any): Объект для сравнения

        Returns:
            bool: True если даты равны, иначе False
        """
        if not isinstance(other, Date):
            return NotImplemented
        return self.to_int() == other.to_int()

    def __gt__(self, other: Any) -> bool:
        """
        Проверяет, больше ли текущая дата другой даты.

        Args:
            other (Any): Объект для сравнения

        Returns:
            bool: True если текущая дата больше, иначе False
        """
        if not isinstance(other, Date):
            return NotImplemented
        return self.to_int() > other.to_int()

    def __lt__(self, other: Any) -> bool:
        """
        Проверяет, меньше ли текущая дата другой даты.

        Args:
            other (Any): Объект для сравнения

        Returns:
            bool: True если текущая дата меньше, иначе False
        """
        if not isinstance(other, Date):
            return NotImplemented
        return self.to_int() < other.to_int()

    def __ge__(self, other: Any) -> bool:
        """
        Проверяет, больше или равна текущая дата другой дате.

        Args:
            other (Any): Объект для сравнения

        Returns:
            bool: True если текущая дата больше или равна, иначе False
        """
        if not isinstance(other, Date):
            return NotImplemented
        return self.to_int() >= other.to_int()

    def __le__(self, other: Any) -> bool:
        """
        Проверяет, меньше или равна текущая дата другой дате.

        Args:
            other (Any): Объект для сравнения

        Returns:
            bool: True если текущая дата меньше или равна, иначе False
        """
        if not isinstance(other, Date):
            return NotImplemented
        return self.to_int() <= other.to_int()

    def __str__(self) -> str:
        """
        Возвращает строковое представление даты.

        Returns:
            str: Строковое представление даты
        """
        return f"{self.day:02d}.{self.month:02d}.{self.year}"

    def __repr__(self) -> str:
        """
        Возвращает официальное строковое представление для отладки.

        Returns:
            str: Строковое представление для отладки
        """
        return f"Date(day={self.day}, month={self.month}, year={self.year})"
