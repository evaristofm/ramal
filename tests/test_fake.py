from app.adapters.fake import InMemoryProcessedMessages, InMemoryConversationHistory
from app.domain import InboundMessage, ChatMessage


def test_register_reconhece_mensagem_repetida():
    processed = InMemoryProcessedMessages()
    message = InboundMessage(id="m1", channel="fake", sender="+55", text="oi")

    assert processed.register(message) is True
    assert processed.register(message) is False

def test_historico_separa_clientes_e_respeita_o_limite():
    history = InMemoryConversationHistory()
    history.add("fake", "ana", ChatMessage("user", "oi"))
    history.add("fake", "ana", ChatMessage("assistant", "olá"))
    history.add("fake", "bia", ChatMessage("user", "cancelar"))

    assert history.recent("fake", "ana", limit=1) == [ChatMessage("assistant", "olá")]
    assert history.recent("fake", "bia") == [ChatMessage("user", "cancelar")]
    assert history.recent("fake", "caio") == []