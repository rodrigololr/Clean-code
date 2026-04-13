"""
Exemplo: funções puras e composição simples.
"""

from typing import Callable, Iterable, List


def map_fn(fn: Callable[[int], int], values: Iterable[int]) -> List[int]:
    """Aplica fn a cada valor e retorna a lista resultante (função pura)."""
    return [fn(v) for v in values]


def increment(x: int) -> int:
    return x + 1


def double(x: int) -> int:
    return x * 2


def composed_example(values: Iterable[int]) -> List[int]:
    """Mostra composição: primeiro incrementa, depois dobra."""
    incremented = map_fn(increment, values)
    return map_fn(double, incremented)
