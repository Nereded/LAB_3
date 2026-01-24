from dataclasses import dataclass


@dataclass
class Date:
    day: int
    month: int
    year: int

    def __init__(self, date_str: str):
        parts = date_str.split('.')
        self.day = int(parts[0])
        self.month = int(parts[1])
        self.year = int(parts[2])

    def __repr__(self) -> str:
        return f"Date(day={self.day}, month={self.month}, year={self.year})"

    def __lt__(self, other):
        return (self.year, self.month, self.day) < (other.year, other.month, other.day)

    def __le__(self, other):
        return (self.year, self.month, self.day) <= (other.year, other.month, other.day)

    def __gt__(self, other):
        return (self.year, self.month, self.day) > (other.year, other.month, other.day)

    def __ge__(self, other):
        return (self.year, self.month, self.day) >= (other.year, other.month, other.day)

    def __eq__(self, other):
        return (self.year, self.month, self.day) == (other.year, other.month, other.day)

    def __ne__(self, other):
        return not self == other

    def to_number(self):
        return self.day + 40 * self.month + 500 * self.year

    def __str__(self):
        return f"{self.day:02d}.{self.month:02d}.{self.year:04d}"