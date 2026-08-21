from abc import ABC, abstractmethod
from typing import Optional
from builtins import NotImplementedError


class IWhatsappProvider(ABC):
    """Contrato para integração com o provedor de WhatsApp (Evolution API)."""

    @abstractmethod
    async def send_text_message(self, phone_number: str, message: str) -> bool:
        """
        Envia uma mensagem para o número de telefone especificado.
        """
        raise NotImplementedError

    @abstractmethod
    async def send_media_message(
        self,
        phone_number: str,
        media_url: str,
        caption: Optional[str] = None,
        media_type: str = "image",
    ) -> bool:
        """
        Envia uma mensagem de mídia (imagem, vídeo, áudio) para o número de telefone especificado.
        """
        raise NotImplementedError
