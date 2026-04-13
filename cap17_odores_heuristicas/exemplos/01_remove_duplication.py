"""
Exemplo: remover duplicação e manter funções pequenas e expressivas.
"""


def _clean_token(value: str) -> str:
    """Normaliza espaços internos e externos de uma string."""
    return " ".join(value.strip().split())


def normalize_name(name: str) -> str:
    """Normaliza nome para formato título."""
    return _clean_token(name).title()


def normalize_email(email: str) -> str:
    """Normaliza e-mail removendo espaços e forçando minúsculas."""
    return _clean_token(email).replace(" ", "").lower()


def deduplicate_tags(tags: list[str]) -> list[str]:
    """Remove duplicações de tags com comparação case-insensitive."""
    seen: set[str] = set()
    cleaned_tags: list[str] = []

    for tag in tags:
        normalized = _clean_token(tag).lower()
        if normalized and normalized not in seen:
            seen.add(normalized)
            cleaned_tags.append(normalized)

    return cleaned_tags


def build_profile(name: str, email: str, tags: list[str]) -> dict[str, object]:
    """Monta perfil aplicando normalização sem duplicar regras."""
    return {
        "name": normalize_name(name),
        "email": normalize_email(email),
        "tags": deduplicate_tags(tags),
    }


if __name__ == "__main__":
    profile = build_profile(
        "  ana   silva ",
        " Ana.SILVA @Email.com ",
        ["Python", "python", "  clean-code "],
    )
    print(profile)
