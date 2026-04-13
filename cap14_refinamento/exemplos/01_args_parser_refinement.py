"""
Exemplo: parser de argumentos com refinamento sucessivo e erros claros.
"""

from collections.abc import Callable


class ArgsParseError(ValueError):
    """Erro de parsing com mensagem orientada ao usuário."""


def _parse_bool(raw: str) -> bool:
    """Converte string para booleano aceitando formatos comuns."""
    mapping = {"true": True, "false": False, "1": True, "0": False}
    key = raw.strip().lower()
    if key not in mapping:
        raise ArgsParseError(f"boolean inválido: {raw}")
    return mapping[key]


def _parse_int(raw: str) -> int:
    """Converte string para inteiro com erro padronizado."""
    try:
        return int(raw)
    except ValueError as exc:
        raise ArgsParseError(f"inteiro inválido: {raw}") from exc


def _parse_str(raw: str) -> str:
    """Retorna string sanitizada."""
    return raw.strip()


def parse_args(tokens: list[str], schema: dict[str, type]) -> dict[str, object]:
    """Faz parsing de pares `-chave valor` baseado em schema explícito."""
    if len(tokens) % 2 != 0:
        raise ArgsParseError("argumentos devem vir em pares '-chave valor'")

    parsers: dict[type, Callable[[str], object]] = {
        bool: _parse_bool,
        int: _parse_int,
        str: _parse_str,
    }

    parsed: dict[str, object] = {}
    for index in range(0, len(tokens), 2):
        key_token = tokens[index]
        raw_value = tokens[index + 1]

        if not key_token.startswith("-"):
            raise ArgsParseError(f"chave inválida: {key_token}")

        key = key_token.removeprefix("-")
        if key not in schema:
            raise ArgsParseError(f"opção desconhecida: {key}")

        expected_type = schema[key]
        parser = parsers.get(expected_type)
        if parser is None:
            raise ArgsParseError(f"tipo não suportado para '{key}': {expected_type}")

        parsed[key] = parser(raw_value)

    return parsed


if __name__ == "__main__":
    config = parse_args(
        ["-l", "true", "-p", "8080", "-d", "/tmp"],
        schema={"l": bool, "p": int, "d": str},
    )
    print(config)
