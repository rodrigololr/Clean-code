"""
Exemplo: modelagem simples para evitar arrays e números mágicos
"""

FLAGGED = 4


class Cell:
    def __init__(self, status: int):
        self.status = status

    def is_flagged(self) -> bool:
        return self.status == FLAGGED


def get_flagged_cells(game_board):
    return [cell for cell in game_board if cell.is_flagged()]
