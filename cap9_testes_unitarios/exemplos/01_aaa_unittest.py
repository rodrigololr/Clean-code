"""
Exemplo: testes unitários legíveis com padrão Arrange-Act-Assert (AAA).
"""

import unittest


def normalize_username(raw: str) -> str:
    """Normaliza username removendo espaços extras e forçando minúsculas."""
    normalized = raw.strip().lower().replace(" ", "_")
    if not normalized:
        raise ValueError("username must not be blank")
    return normalized


class NormalizeUsernameTest(unittest.TestCase):
    """Testes de unidade que documentam o comportamento esperado."""

    def test_should_normalize_spaces_and_case(self) -> None:
        """Caso nominal: limpa espaços e normaliza para minúsculas."""
        # Arrange
        raw_username = "  Maria Silva  "

        # Act
        result = normalize_username(raw_username)

        # Assert
        self.assertEqual(result, "maria_silva")

    def test_should_raise_when_username_is_blank(self) -> None:
        """Entrada vazia deve falhar com erro explícito."""
        # Arrange
        raw_username = "   "

        # Act / Assert
        with self.assertRaises(ValueError):
            normalize_username(raw_username)


if __name__ == "__main__":
    unittest.main()
