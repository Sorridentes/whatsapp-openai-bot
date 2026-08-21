from abc import ABC, abstractmethod
from typing import Optional
from builtins import NotImplementedError
from domain.entities.message import Message
from domain.entities.conversation import Conversation
from domain.entities.user import User


class IConversationRepository(ABC):
    @abstractmethod
    async def get_by_phone_number(self, phone_number: str) -> Optional[Conversation]:
        """Recupera uma conversa pelo número de telefone do usuário."""
        raise NotImplementedError

    @abstractmethod
    async def save_message(self, message: Message) -> None:
        """Salva uma mensagem na conversa correspondente."""
        raise NotImplementedError

    @abstractmethod
    async def save_user(self, user: User) -> None:
        """Cria ou atualiza os dados do usuário."""
        raise NotImplementedError
