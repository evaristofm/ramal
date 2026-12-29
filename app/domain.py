from dataclasses import dataclass


@dataclass(frozen=True)
class InboundMessage:
    id: str
    channel: str
    sender: str
    text: str
