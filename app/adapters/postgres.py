from psycopg_pool import ConnectionPool

from app.domain import InboundMessage


class PostgresProcessedMessages:
    def __init__(self, pool: ConnectionPool) -> None:
        self.pool = pool

    def register(self, message: InboundMessage) -> bool:
        with self.pool.connection() as conn:
            cursor = conn.execute(
                """
                INSERT INTO processed_messages (channel, message_id)
                VALUES (%s, %s)
                ON CONFLICT DO NOTHING
                """,
                (message.channel, message.id)
            )
            return cursor.rowcount == 1
            