"""
Exemplo: tratamento de erro — usar exceções com contexto e wrappers.
"""

from typing import Any


class StorageError(Exception):
    """Erro genérico do componente de armazenamento."""


class FileNotFoundStorageError(StorageError):
    pass


def read_section(filename: str) -> str:
    """Lê o conteúdo de um arquivo e encapsula erros com contexto.

    Lança FileNotFoundStorageError se o arquivo não existir.
    """
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError as e:
        raise FileNotFoundStorageError(
            f"could not find storage file: {filename}"
        ) from e


def process_section(filename: str) -> str:
    """Exemplo de fluxo: define escopo de try/except e lida com exceções em nível superior."""
    try:
        content = read_section(filename)
    except FileNotFoundStorageError as e:
        # aqui podemos registar, adaptar mensagem ou reagir ao erro
        raise
    # processamento simples
    return content.strip()
