from dataclasses import dataclass


@dataclass
class FIO:
    surname: str
    name: str
    patronymic: str

    def __init__(self, fio_str: str):
        parts = fio_str.split()
        self.surname = parts[0]
        self.name = parts[1]
        self.patronymic = parts[2]

    def __repr__(self) -> str:
        return f"FIO(surname='{self.surname}', name='{self.name}', patronymic='{self.patronymic}')"

    def __hash__(self):
        full_string = self.surname + self.name + self.patronymic
        hash_value = 0
        for char in full_string:
            hash_value = hash_value * 31 + ord(char)
        return hash_value

    def __lt__(self, other):
        return str(self) < str(other)

    def __le__(self, other):
        return str(self) <= str(other)

    def __gt__(self, other):
        return str(self) > str(other)

    def __ge__(self, other):
        return str(self) >= str(other)

    def __eq__(self, other):
        return (self.surname, self.name, self.patronymic) == (other.surname, other.name, other.patronymic)

    def __ne__(self, other):
        return not self == other

    def __str__(self):
        return f"{self.surname} {self.name} {self.patronymic}"