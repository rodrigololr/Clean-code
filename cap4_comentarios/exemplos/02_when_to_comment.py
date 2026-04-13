"""
Exemplo: quando comentar (apenas justificativas ou 'why'), e quando preferir código claro.
"""


def compute_checksum(data: bytes) -> int:
    """Calcula uma soma simples de verificação para detecção rápida de corrupção.

    Observação: esse algoritmo é propositalmente simples para detectar alterações
    acidentais; não se destina à segurança criptográfica.
    """
    return sum(data) % 256


def complicated_algorithm(items: list[int]) -> int:
    """Implementação baseada numa heurística conhecida.

    Why: usamos essa heurística porque ela reduz o número de falsos positivos
    em cenários com muitos elementos quase-duplicados.
    """
    # comentário breve explicando por que essa abordagem foi escolhida
    total = 0
    for i, v in enumerate(items):
        total += (v * (i + 1)) % 97
    return total
