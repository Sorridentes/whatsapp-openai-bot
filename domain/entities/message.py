from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional
from domain.entities.enums import MessageType, MessageDirection

@dataclass
class Message:
    id: str
    phone_number: str # O número do contato
    content: str
    direction: MessageDirection
    message_type: MessageType = MessageType.TEXT
    timestamp: datetime = field(default_factory=datetime.utcnow)

    # Propriedades para mídias (quando não for apenas texto)
    media_url: Optional[str] = None
    mime_type: Optional[str] = None

    def is_media(self) -> bool:
        """Regra de negócio: verifica se a mensagem contém mídia"""
        return self.message_type in [MessageType.IMAGE, MessageType.VIDEO, MessageType.Document]
