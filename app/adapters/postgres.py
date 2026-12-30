from psycopg_pool import ConnectionPool

from app.domain import ChatMessage, InboundMessage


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

class PostgresConversationHistory:
    def __init__(self, pool: ConnectionPool) -> None:
        self.pool = pool

    def add(self, channel: str, contact: str, message: ChatMessage) -> None:
        with self.pool.connection() as conn:
            conn.execute(
                """
                INSERT INTO messages (channel, contact, role, text)
                VALUES (%s, %s, %s, %s)
                """, 
                (channel, contact, message.role, message.text)
            )

    def recent(self, channel: str, contact: str, limit: int = 20) -> list[ChatMessage]:
        with self.pool.connection() as conn:
            rows = conn.execute(
                """
                SELECT role, text FROM messages
                WHERE channel = %s AND contact = %s
                ORDER BY id DESC
                LIMIT %s
                """,
                (channel, contact, limit),
            ).fetchall()
    
        return [ChatMessage(role=row[0], text=row[1]) for row in reversed(rows)]