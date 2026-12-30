from fastapi import FastAPI
from contextlib import asynccontextmanager

from psycopg_pool import ConnectionPool

from app.adapters.fake import FakeSender, EchoResponder
from app.adapters.postgres import PostgresConversationHistory, PostgresProcessedMessages
from app.domain import InboundMessage
from app.schemas import FakeWebhook
from app.use_cases import HandleInboundMessage

from app.config import settings


pool: ConnectionPool = ConnectionPool(
    settings.database_url, 
    min_size=1, 
    max_size=10,
    open=False
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    pool.open()
    yield
    pool.close()

app = FastAPI(title="Ramal", lifespan=lifespan)

handler = HandleInboundMessage(
    sender=FakeSender(), 
    responder=EchoResponder(), 
    processed=PostgresProcessedMessages(pool),
    history=PostgresConversationHistory(pool))


@app.post("/webhooks/fake")
def receive(payload: FakeWebhook) -> dict[str, str]:
    handler.execute(
        InboundMessage(
            id=payload.message_id,
            channel="fake",
            sender=payload.from_number,
            text=payload.body,
        )
    )
    return {"status": "ok"}