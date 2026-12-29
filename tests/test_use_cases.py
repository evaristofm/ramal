from app.adapters.fake import EchoResponder, FakeSender, InMemoryProcessedMessages
from app.domain import InboundMessage
from app.use_cases import HandleInboundMessage


def make_message() -> InboundMessage:
    return InboundMessage(id="m1", channel="fake", sender="+5511999990000", text="oi")


def test_responde_a_mensagem():
    sender = FakeSender()
    processed = InMemoryProcessedMessages()
    HandleInboundMessage(sender, EchoResponder(), processed).execute(make_message())
    assert sender.sent == [("+5511999990000", "Você disse: oi")]


def test_webhook_repetido_nao_responde_duas_vezes():
    sender = FakeSender()
    processed = InMemoryProcessedMessages()
    handler = HandleInboundMessage(sender, EchoResponder(), processed)
    handler.execute(make_message())
    handler.execute(make_message())
    assert len(sender.sent) == 1