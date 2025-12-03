"""
Модуль для работы с ФИО.
"""

from dataclasses import dataclass


@dataclass
class FIO:
    """Класс для представления ФИО."""

    surname: str
    name: str
    patronymic: str

    def __str__(self) -> str:
        """
        Возвращает строковое представление ФИО.

        Returns:
            str: Строковое представление ФИО
        """
        return f"{self.surname} {self.name} {self.patronymic}"

    def __repr__(self) -> str:
        """
        Возвращает официальное строковое представление для отладки.

        Returns:
            str: Строковое представление для отладки
        """
        return f"FIO(surname='{self.surname}', name='{self.name}', patronymic='{self.patronymic}')"
