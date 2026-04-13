"""
Exemplo: abstração de dados — esconder implementação e expor operações.

Classe Point que não expõe a representação interna (cartesiana/polar).
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Tuple


@dataclass
class Point:
    """Representa um ponto sem expor sua implementação interna.

    Fornece métodos para obter/definir coordenadas em formatos cartesianas e polares.
    """

    _x: float
    _y: float

    @classmethod
    def from_cartesian(cls, x: float, y: float) -> "Point":
        return cls(x, y)

    @classmethod
    def from_polar(cls, r: float, theta: float) -> "Point":
        x = r * math.cos(theta)
        y = r * math.sin(theta)
        return cls(x, y)

    def to_cartesian(self) -> Tuple[float, float]:
        return self._x, self._y

    def to_polar(self) -> Tuple[float, float]:
        r = math.hypot(self._x, self._y)
        theta = math.atan2(self._y, self._x)
        return r, theta

    def set_cartesian(self, x: float, y: float) -> None:
        self._x = x
        self._y = y

    def set_polar(self, r: float, theta: float) -> None:
        self._x = r * math.cos(theta)
        self._y = r * math.sin(theta)


def distance(a: Point, b: Point) -> float:
    """Distância Euclidiana entre dois pontos (usa apenas a API pública)."""
    ax, ay = a.to_cartesian()
    bx, by = b.to_cartesian()
    return math.hypot(ax - bx, ay - by)
