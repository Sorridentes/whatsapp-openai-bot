from typing import Literal, List
from .content_item import ContentItem

class Message:
    def __init__(self, ident: str, role: Literal["assistant", "user"], content: List[ContentItem]):
        self.ident = ident
        self.role = role
        self.content = content
