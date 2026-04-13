"""
Exemplo: uso de espaçamento vertical e agrupamento lógico para legibilidade.
"""

from typing import List


def process_pipeline(data: List[int]) -> List[int]:
    """Pipeline simples: validação, transformação e agregação."""

    # Validação
    if not data:
        return []

    # Transformação
    transformed = [x * 2 for x in data]

    # Agregação
    result = [x for x in transformed if x % 3 == 0]
    return result
