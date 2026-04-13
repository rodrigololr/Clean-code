"""
Exemplo: nomes de funções e variáveis que revelam intenção
"""

from datetime import datetime, timezone


def elapsed_time_in_days(created: datetime, now: datetime) -> int:
    """Retorna o número de dias completos entre created e now."""
    delta = now - created
    return delta.days


if __name__ == "__main__":
    created = datetime(2023, 1, 1, tzinfo=timezone.utc)
    now = datetime.now(timezone.utc)
    print(f"Days since creation: {elapsed_time_in_days(created, now)}")
