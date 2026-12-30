from typing import Literal
from dataclasses import dataclass


@dataclass(frozen=True)
class InboundMessage:
    id: str
    channel: str
    sender: str
    text: str


@dataclass(frozen=True)
class ChatMessage:
    role: Literal["user", "assistant"]
    text: str
