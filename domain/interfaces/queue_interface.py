from abc import ABC, abstractmethod
from typing import List
from builtins import NotImplementedError
from domain.entities.message import Message


class IQueueService(ABC):
    """Contrato para enfileiramento e gerenciamento de lotes de mensagens.."""

    @abstractmethod
    async def push_message(self, message: Message) -> None:
        """Adiciona uma mensagem recebida à fila de processamento."""
        raise NotImplementedError

    @abstractmethod
    async def pop_batch(self, batch_size: int = 10) -> List[Message]:
        """Remove e retorna um lote de mensagens para processamento."""
        raise NotImplementedError

    @abstractmethod
    async def get_pending_count(self) -> int:
        """Retorna a quantidade de mensagens pendentes na fila."""
        raise NotImplementedError
