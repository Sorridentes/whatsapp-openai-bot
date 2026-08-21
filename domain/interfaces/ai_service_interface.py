from abc import ABC, abstractmethod
from typing import List
from builtins import NotImplementedError
from domain.entities.message import Message


class IAIService(ABC):
    """Contrato para integração com serviço de IA (OpenAI GPT)."""

    @abstractmethod
    async def generate_response(self, prompt: str, history: List[Message]) -> str:
        """
        Recebe a nova mensagem/prompt do usuário e o histórico recente
        para gerar a resposta final formatada.
        """
        raise NotImplementedError
