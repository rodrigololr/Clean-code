"""
Exemplo: separar construção do sistema (bootstrap) da execução.
"""

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class User:
    """Entidade simples de usuário."""

    email: str


class UserRepository(Protocol):
    """Contrato da persistência usado pelo serviço de domínio."""

    def save(self, user: User) -> None:
        """Persiste um usuário."""


class InMemoryUserRepository:
    """Implementação concreta para ambiente local/exemplo."""

    def __init__(self) -> None:
        self._users: list[User] = []

    def save(self, user: User) -> None:
        self._users.append(user)

    def all_users(self) -> list[User]:
        """Retorna uma cópia dos usuários para leitura."""
        return list(self._users)


class UserService:
    """Regra de negócio desacoplada da infraestrutura."""

    def __init__(self, repository: UserRepository) -> None:
        self._repository = repository

    def register(self, email: str) -> User:
        """Registra usuário validando entrada mínima."""
        if "@" not in email:
            raise ValueError("email inválido")
        user = User(email=email.strip().lower())
        self._repository.save(user)
        return user


def bootstrap_user_service() -> tuple[UserService, InMemoryUserRepository]:
    """Fase de construção: cria e conecta dependências."""
    repository = InMemoryUserRepository()
    service = UserService(repository=repository)
    return service, repository


if __name__ == "__main__":
    user_service, repository = bootstrap_user_service()
    user_service.register("Alice@Example.com")
    print([u.email for u in repository.all_users()])
