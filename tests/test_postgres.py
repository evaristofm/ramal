from uuid import uuid4

from app.adapters.postgres import PostgresProcessedMessages
from app.domain import InboundMessage

DATABASE_URL = "postgresql://ramal:ramal@localhost:5432/ramal"


def test_register_reconhece_mensagem_repetida():
    processed = PostgresProcessedMessages(DATABASE_URL)
    message = InboundMessage(id=str(uuid4()), channel="fake", sender="+55", text="oi")

    assert processed.register(message) is True
    assert processed.register(message) is False