"""
Exemplo: docstrings úteis em módulo e funções.
"""

from typing import List


def calculate_mean(values: List[float]) -> float:
    """Calcula a média de uma lista de números.

    Levanta ValueError se a lista estiver vazia — essa é uma pré-condição clara.
    """
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)


class Statistics:
    """Encapsula operações estatísticas simples."""

    def __init__(self, values: List[float]) -> None:
        self.values = values

    def mean(self) -> float:
        """Retorna a média dos valores armazenados."""
        return calculate_mean(self.values)
