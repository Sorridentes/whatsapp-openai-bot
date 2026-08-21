from dataclasses import dataclass
from typing import Optional

@dataclass
class User:
    phone_number: str
    name: Optional[str] = None
    is_active: bool = True

    def format_phone(self) -> str:
        """Regra de negócio: garante que o telefone retorne apensa os números"""
        return ''.join(filter(str.isdigit, self.phone_number))