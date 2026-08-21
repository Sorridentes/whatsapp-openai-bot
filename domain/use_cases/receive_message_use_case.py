from typing import List
import uuid
import logging
from domain.entities.message import Message
from domain.entities.enums import MessageType, MessageDirection
from domain.interfaces.queue_interface import IQueueService

logger = logging.getLogger(__name__)


class ReceiveMessageUseCase:
    def __init__(self, queue_service: IQueueService, authorized_nubers: List[str]):
        self.queue_service = queue_service
        self.authorized_numbers = authorized_nubers

    async def execute(
        self, phone_number: str, content: str, msg_type: str = "text"
    ) -> bool:
        """Processa a chegada de uma nova mensagem"""

        if phone_number not in self.authorized_numbers:
            logger.warning(
                f"Mensagem recebida de número não autorizado: {phone_number}"
            )
            return False

        try:
            message_type_enum = MessageType(msg_type)
        except ValueError:
            message_type_enum = MessageType.TEXT

        message = Message(
            id=str(uuid.uuid4()),
            phone_number=phone_number,
            content=content,
            direction=MessageDirection.INBOUND,
            message_type=message_type_enum,
        )

        await self.queue_service.push_message(message)
        return True
