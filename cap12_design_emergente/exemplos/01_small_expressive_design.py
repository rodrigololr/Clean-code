"""
Exemplo: design emergente com funções pequenas, expressivas e testáveis.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class CartItem:
    """Item de carrinho com preço unitário e quantidade."""

    name: str
    unit_price: float
    quantity: int = 1


def line_total(item: CartItem) -> float:
    """Calcula total de linha (sem duplicação de regra)."""
    return item.unit_price * item.quantity


def subtotal(items: list[CartItem]) -> float:
    """Soma os totais das linhas de pedido."""
    return sum(line_total(item) for item in items)


def apply_discount(amount: float, percent: float) -> float:
    """Aplica desconto percentual com validação de faixa."""
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    return amount * (1 - percent / 100)


def final_total(items: list[CartItem], discount_percent: float = 0.0) -> float:
    """Orquestra o cálculo de forma legível e incremental."""
    return round(apply_discount(subtotal(items), discount_percent), 2)


if __name__ == "__main__":
    cart = [CartItem("Livro", 80.0, 1), CartItem("Caneta", 5.0, 2)]
    print(final_total(cart, discount_percent=10))
