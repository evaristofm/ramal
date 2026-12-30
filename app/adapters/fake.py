from datetime import date

from app.scheduling import Appointment
from app.domain import ChatMessage, InboundMessage


class FakeSender:
    def __init__(self) -> None:
        self.sent: list[tuple[str, str]] = []

    def send(self, to: str, text: str) -> None:
        self.sent.append((to, text))
        print(f"FakeSender: Sent message to {to}: {text}")


class EchoResponder:
    def reply(self, history: list[ChatMessage]) -> str:
       return f"Você disse: {history[-1].text}"


class InMemoryProcessedMessages:
    def __init__(self):
        self.seen: set[tuple[str, str]] = set()

    def register(self, message: InboundMessage) -> bool:
        key = (message.channel, message.id)
        if key in self.seen:
            return False
        self.seen.add(key)
        return True


class InMemoryConversationHistory:
    def __init__(self) -> None:
        self.conversations: dict[tuple[str, str], list[ChatMessage]] = {}

    def add(self, channel: str, contact: str, message: ChatMessage) -> None:
        key = (channel, contact)
        if key not in self.conversations:
            self.conversations[key] = []
        self.conversations[key].append(message)

    def recent(self, channel: str, contact: str, limit: int = 20) -> list[ChatMessage]:
        key = (channel, contact)
        return self.conversations.get(key, [])[-limit:]


class InMemoryCalendar:
    def __init__(self, appointments: list[Appointment]) -> None:
        self.appointments = appointments

    def booked_on(self, day: date) -> list[Appointment]:
        return [appointment for appointment in self.appointments if appointment.start.date() == day]