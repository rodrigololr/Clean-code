"""
Exemplo: funções de ordem superior e uso básico de callbacks
"""

from typing import Callable, Iterable, List


def apply_to_all(values: Iterable[int], fn: Callable[[int], int]) -> List[int]:
    """Aplica fn a todos os valores e retorna a lista resultante."""
    return [fn(v) for v in values]


def filter_values(values: Iterable[int], predicate: Callable[[int], bool]) -> List[int]:
    """Filtra valores segundo predicate."""
    return [v for v in values if predicate(v)]


def example_usage(values: Iterable[int]) -> List[int]:
    """Combina filter + map via funções de ordem superior."""
    evens = filter_values(values, lambda x: x % 2 == 0)
    return apply_to_all(evens, lambda x: x * x)
