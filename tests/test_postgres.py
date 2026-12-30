from uuid import uuid4

from psycopg_pool import ConnectionPool

from app.adapters.postgres import PostgresProcessedMessages, PostgresConversationHistory
from app.domain import InboundMessage, ChatMessage


def test_register_reconhece_mensagem_repetida(pool: ConnectionPool):
    processed = PostgresProcessedMessages(pool)
    message = InboundMessage(id=str(uuid4()), channel="fake", sender="+55", text="oi")

    assert processed.register(message) is True
    assert processed.register(message) is False


def test_historico_retorna_as_ultimas_em_ordem(pool: ConnectionPool):
    contact = str(uuid4())
    history = PostgresConversationHistory(pool)
    history.add("fake", contact, ChatMessage("user", "um"))
    history.add("fake", contact, ChatMessage("assistant", "dois"))
    history.add("fake", contact, ChatMessage("user", "três"))

    assert history.recent("fake", contact, limit=2) == [
        ChatMessage("assistant", "dois"),
        ChatMessage("user", "três"),
    ]
