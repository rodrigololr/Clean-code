"""
Exemplo: classe com responsabilidade única e alta coesão.
"""

from dataclasses import dataclass


@dataclass
class Version:
    major: int
    minor: int
    build: int

    def __str__(self) -> str:
        return f"{self.major}.{self.minor}.{self.build}"


class SuperDashboard:
    """Classe reduzida que delega responsabilidades para manter SRP."""

    def __init__(self, version: Version) -> None:
        self._version = version

    def get_version(self) -> str:
        return str(self._version)
