from dataclasses import dataclass, field
from typing import List
from domain.entities.message import Message
from domain.entities.user import User

@dataclass
class Conversation:
    user: User
    messages: List[Message] = field(default_factory=list)

    def add_message(self, message: Message):
        """Regra de negócio: adiciona uma mensagem à conversa"""
        if message.phone_number != self.user.phone_number:
            raise ValueError("A mensagem não pertence a este usuário.")
        self.messages.append(message)

    def get_recent_history(self, limit: int = 10) -> List[Message]:
        """Regra de negócio: retorna as últimas N mensagens para dar contexto à OpenAI"""
        # Ordena por timestamp para garantir a linha do tempo correta
        sorted_messages = sorted(self.messages, key=lambda m: m.timestamp)
        return sorted_messages[-limit:]
