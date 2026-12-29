from app.domain import InboundMessage


class FakeSender:
    def __init__(self) -> None:
        self.sent: list[tuple[str, str]] = []

    def send(self, to: str, text: str) -> None:
        self.sent.append((to, text))
        print(f"FakeSender: Sent message to {to}: {text}")


class EchoResponder:
    def reply(self, message: InboundMessage) -> str:
        return f"Você disse: {message.text}"


class InMemoryProcessedMessages:
    def __init__(self):
        self.seen: set[tuple[str, str]] = set()

    def register(self, message: InboundMessage) -> bool:
        key = (message.channel, message.id)
        if key in self.seen:
            return False
        self.seen.add(key)
        return True
    