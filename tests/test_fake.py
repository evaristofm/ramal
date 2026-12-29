from app.adapters.fake import InMemoryProcessedMessages
from app.domain import InboundMessage


def test_register_reconhece_mensagem_repetida():
    processed = InMemoryProcessedMessages()
    message = InboundMessage(id="m1", channel="fake", sender="+55", text="oi")

    assert processed.register(message) is True
    assert processed.register(message) is False