import uuid
from domain.entities.message import Message
from domain.entities.enums import MessageDirection
from domain.interfaces.queue_interface import IQueueService
from domain.interfaces.repository_interface import IConversationRepository
from domain.interfaces.ai_service_interface import IAIService
from domain.interfaces.whatsapp_provider_interface import IWhatsappProvider


class ProcessBatchUseCase:
    def __init__(
        self,
        queue_service: IQueueService,
        repository: IConversationRepository,
        ai_service: IAIService,
        whatsapp_provider: IWhatsappProvider,
    ):
        self.queue_service = queue_service
        self.repository = repository
        self.ai_service = ai_service
        self.whatsapp_provider = whatsapp_provider

    async def execute(self, batch_size: int = 10):
        """Puxa mensagens da fila e processa as respostas usando IA."""

        messages_to_process = await self.queue_service.pop_batch(batch_size)

        if not messages_to_process:
            return

        for inbound_message in messages_to_process:
            phone_number = inbound_message.phone_number

            await self.repository.save_message(inbound_message)

            conversation = await self.repository.get_by_phone_number(phone_number)
            history = conversation.get_recent_history(limit=10) if conversation else []

            # Processa a mensagem usando IA
            ai_response_text = await self.ai_service.generate_response(
                prompt=inbound_message.content, history=history
            )

            success = await self.whatsapp_provider.send_text_message(
                phone_number=phone_number, text=ai_response_text
            )

            if success:
                outbound_message = Message(
                    id=str(uuid.uuid4()),
                    phone_number=phone_number,
                    content=ai_response_text,
                    direction=MessageDirection.OUTBOUND,
                )

                # Salva a mensagem de resposta no repositório
                await self.repository.save_message(outbound_message)
