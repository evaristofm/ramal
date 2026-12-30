from uuid import uuid4

from psycopg_pool import ConnectionPool

from app.adapters.postgres import PostgresProcessedMessages
from app.domain import InboundMessage

DATABASE_URL = "postgresql://ramal:ramal@localhost:5432/ramal"


def test_register_reconhece_mensagem_repetida():
    pool: ConnectionPool = ConnectionPool(DATABASE_URL, min_size=1, open=False)
    with pool:
        processed = PostgresProcessedMessages(pool)
        message = InboundMessage(id=str(uuid4()), channel="fake", sender="+55", text="oi")

        assert processed.register(message) is True
        assert processed.register(message) is False
