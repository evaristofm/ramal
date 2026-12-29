from typing import Protocol

from app.domain import InboundMessage


class MessageSender(Protocol):
    def send(self, to: str, text: str) -> None:
        """Send a message to the specified recipient."""
        ...


class Responder(Protocol):
    def reply(self, message: InboundMessage) -> str:
        """Reply to an inbound message."""
        ...
