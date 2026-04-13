"""
Exemplo: layout de módulo — ordem clara de seções e imports.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List

# Constantes do módulo
DEFAULT_THRESHOLD = 0.75


@dataclass
class Item:
    id: str
    score: float


def normalize_scores(
    items: List[Item], threshold: float = DEFAULT_THRESHOLD
) -> List[Item]:
    """Normaliza scores e filtra itens abaixo do limiar."""
    normalized: List[Item] = []
    for it in items:
        normalized_score = math.tanh(it.score)
        if normalized_score >= threshold:
            normalized.append(Item(id=it.id, score=normalized_score))
    return normalized
