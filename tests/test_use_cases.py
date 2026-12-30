from app.adapters.fake import (
    EchoResponder,
    FakeSender,
    InMemoryConversationHistory,
    InMemoryProcessedMessages,
)
from app.domain import ChatMessage, InboundMessage
from app.use_cases import HandleInboundMessage


def make_message() -> InboundMessage:
    return InboundMessage(id="m1", channel="fake", sender="+5511999990000", text="oi")


def test_responde_a_mensagem():
    sender = FakeSender()
    processed = InMemoryProcessedMessages()
    history = InMemoryConversationHistory()
    HandleInboundMessage(sender, EchoResponder(), processed, history).execute(make_message())
    assert sender.sent == [("+5511999990000", "Você disse: oi")]


def test_webhook_repetido_nao_responde_duas_vezes():
    sender = FakeSender()
    processed = InMemoryProcessedMessages()
    history = InMemoryConversationHistory()
    handler = HandleInboundMessage(sender, EchoResponder(), processed, history)
    handler.execute(make_message())
    handler.execute(make_message())
    assert len(sender.sent) == 1

def test_salva_a_conversa_no_historico():
    history = InMemoryConversationHistory()
    handler = HandleInboundMessage(
        FakeSender(), EchoResponder(), InMemoryProcessedMessages(), history
    )
    handler.execute(make_message())

    assert history.recent("fake", "+5511999990000") == [
        ChatMessage("user", "oi"),
        ChatMessage("assistant", "Você disse: oi"),
    ]