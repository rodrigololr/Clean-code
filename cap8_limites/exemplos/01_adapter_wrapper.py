"""
Exemplo: encapsular dependências externas em wrappers/adapters para reduzir acoplamento.
"""

from typing import Protocol, runtime_checkable


@runtime_checkable
class Transmitter(Protocol):
    def transmit(self, frequency: float, data: bytes) -> bool: ...


class DummyTransmitter:
    """Implementação de exemplo usada durante desenvolvimento."""

    def transmit(self, frequency: float, data: bytes) -> bool:
        # simula transmissão
        return True


class TransmitterAdapter:
    """Adapter que encapsula uma API de terceiros e fornece uma interface controlada."""

    def __init__(self, inner: Transmitter) -> None:
        self._inner = inner

    def transmit(self, frequency: float, data: bytes) -> bool:
        # aqui podemos adaptar erros, logging e validações
        return self._inner.transmit(frequency, data)
