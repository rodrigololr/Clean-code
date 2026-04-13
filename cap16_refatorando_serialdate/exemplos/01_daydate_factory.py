"""
Exemplo: refatoração para factory methods + enum (estilo DayDate).
"""

from dataclasses import dataclass
from datetime import date
from enum import Enum


class Weekday(Enum):
    """Enum explícito para evitar números mágicos de dia da semana."""

    MONDAY = "monday"
    TUESDAY = "tuesday"
    WEDNESDAY = "wednesday"
    THURSDAY = "thursday"
    FRIDAY = "friday"
    SATURDAY = "saturday"
    SUNDAY = "sunday"


@dataclass(frozen=True)
class DayDate:
    """Representação imutável de data com fábricas explícitas."""

    year: int
    month: int
    day: int

    @classmethod
    def from_ymd(cls, year: int, month: int, day: int) -> "DayDate":
        """Cria data a partir de componentes separados."""
        return cls(year=year, month=month, day=day)

    @classmethod
    def from_iso(cls, iso_date: str) -> "DayDate":
        """Cria data a partir de string ISO (YYYY-MM-DD)."""
        parsed = date.fromisoformat(iso_date)
        return cls(parsed.year, parsed.month, parsed.day)

    def to_iso(self) -> str:
        """Retorna representação ISO da data."""
        return f"{self.year:04d}-{self.month:02d}-{self.day:02d}"

    def weekday(self) -> Weekday:
        """Converte weekday numérico para enum explícito."""
        mapping = {
            0: Weekday.MONDAY,
            1: Weekday.TUESDAY,
            2: Weekday.WEDNESDAY,
            3: Weekday.THURSDAY,
            4: Weekday.FRIDAY,
            5: Weekday.SATURDAY,
            6: Weekday.SUNDAY,
        }
        week_index = date(self.year, self.month, self.day).weekday()
        return mapping[week_index]


if __name__ == "__main__":
    current = DayDate.from_iso("2026-04-13")
    print(current.to_iso(), current.weekday().value)
