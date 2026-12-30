from datetime import date
from typing import Protocol

from app.domain import ChatMessage, InboundMessage
from app.scheduling import Appointment


class MessageSender(Protocol):
    def send(self, to: str, text: str) -> None:
        """Send a message to the specified recipient."""
        ...


class Responder(Protocol):
    def reply(self, history: list[ChatMessage]) -> str:
        """Reply to an inbound message."""
        ...


class ProcessedMessages(Protocol):
    def register(self, message: InboundMessage) -> bool:
        """True se a mensagem é nova; False se já foi registrada."""
        ...

class ConversationHistory(Protocol):
    def add(self, channel: str, contact: str, message: ChatMessage) -> None:
        """Add a message to the conversation history."""
        ...

    def recent(self, channel: str, contact: str, limit: int = 20) -> list[ChatMessage]:
        """Retrieve recent messages from the conversation history."""
        ...

class Calendar(Protocol):
    def booked_on(self, day: date) -> list[Appointment]: ...