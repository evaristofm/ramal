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
