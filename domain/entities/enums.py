from enum import Enum

class MessageType(Enum):
    TEXT = "text"
    IMAGE = "image"
    VIDEO = "video"
    DOCUMENT = "document"

class MessageDirection(Enum):
    INBOUND = "inbound"     # Mensagem recebida do usuário
    OUTBOUND = "outbound"   # Mensagem enviada pelo bot
