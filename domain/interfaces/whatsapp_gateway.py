from abc import ABC, abstractmethod
from ..entities.message import Message

class WhatsAppGateway(ABC):
    @abstractmethod
    def send_message(self, message: Message):
        pass
