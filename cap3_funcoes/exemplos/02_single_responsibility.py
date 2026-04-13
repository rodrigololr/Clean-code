"""
Exemplo: funções pequenas com responsabilidade única.
"""

from typing import Dict, List


def calculate_subtotal(items: List[Dict[str, float]]) -> float:
    """Calcula o subtotal de uma lista de itens (price * quantity)."""
    return sum(item["price"] * item.get("quantity", 1) for item in items)


def calculate_tax(subtotal: float, tax_rate: float) -> float:
    """Calcula imposto a partir do subtotal e da alíquota."""
    return subtotal * tax_rate


def total_with_tax(items: List[Dict[str, float]], tax_rate: float) -> float:
    """Função de alto nível que compõe subtarefas menores para retornar total."""
    subtotal = calculate_subtotal(items)
    tax = calculate_tax(subtotal, tax_rate)
    return subtotal + tax
