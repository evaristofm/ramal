import psycopg

from app.domain import InboundMessage


class PostgresProcessedMessages:
    def __init__(self, database_url: str) -> None:
        self.database_url = database_url

    def register(self, message: InboundMessage) -> bool:
        with psycopg.connect(self.database_url) as conn:
            cursor = conn.execute(
                """
                INSERT INTO processed_messages (channel, message_id)
                VALUES (%s, %s)
                ON CONFLICT DO NOTHING
                """,
                (message.channel, message.id)
            )
            return cursor.rowcount == 1
            