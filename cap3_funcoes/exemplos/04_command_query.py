"""
Exemplo: separação entre comandos (efeito) e queries (consulta/retorno)
"""

from typing import Dict, List, Tuple


Inventory = Dict[str, int]


def get_stock_level(inventory: Inventory, product_id: str) -> int:
    """Consulta o estoque de um produto. Não causa efeitos colaterais."""
    return inventory.get(product_id, 0)


def remove_from_stock(inventory: Inventory, product_id: str, quantity: int) -> bool:
    """Comando que altera o estado do inventário. Retorna True se removido com sucesso."""
    available = inventory.get(product_id, 0)
    if available < quantity:
        return False
    inventory[product_id] = available - quantity
    return True


def process_order(inventory: Inventory, order_items: List[Tuple[str, int]]) -> bool:
    """Processa um pedido: primeiro valida com queries, então executa comandos."""
    # validação (queries)
    for product_id, qty in order_items:
        if get_stock_level(inventory, product_id) < qty:
            return False

    # execução (comandos)
    for product_id, qty in order_items:
        success = remove_from_stock(inventory, product_id, qty)
        if not success:
            return False
    return True
