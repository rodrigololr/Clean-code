"""
Exemplo: testes como documentação executável do comportamento.
"""

import unittest


def grade_from_score(score: int) -> str:
    """Classifica nota em faixa alfabética."""
    if not 0 <= score <= 100:
        raise ValueError("score must be between 0 and 100")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


class GradeFromScoreTest(unittest.TestCase):
    """Tabela de casos mostra regras de negócio de forma direta."""

    def test_should_classify_boundary_scores(self) -> None:
        """Casos de borda evitam ambiguidades na regra."""
        test_cases = [
            (0, "F"),
            (59, "F"),
            (60, "D"),
            (70, "C"),
            (80, "B"),
            (90, "A"),
            (100, "A"),
        ]
        for score, expected in test_cases:
            with self.subTest(score=score):
                self.assertEqual(grade_from_score(score), expected)

    def test_should_raise_when_score_is_outside_valid_range(self) -> None:
        """Erros inválidos também fazem parte do contrato."""
        with self.assertRaises(ValueError):
            grade_from_score(-1)
        with self.assertRaises(ValueError):
            grade_from_score(101)


if __name__ == "__main__":
    unittest.main()
