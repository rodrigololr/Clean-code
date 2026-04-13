"""
Exemplo: uso de guard clauses (early returns) para reduzir aninhamento.
"""

from typing import Optional


def find_user_by_username(users: list[dict], username: str) -> Optional[dict]:
    """Retorna o usuário com o username informado ou None se não encontrado.

    Usa guard clauses para lidar com entradas inválidas rapidamente.
    """
    if not users:
        return None
    if not username:
        return None

    for user in users:
        if user.get("username") == username:
            return user
    return None


def send_welcome_email(user: Optional[dict]) -> bool:
    """Envia e-mail de boas-vindas se o usuário existir. Retorna True se enviado."""
    if user is None:
        return False
    # envio simulado
    # send_email(user['email'], subject, body)
    return True
