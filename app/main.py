from fastapi import FastAPI

from app.adapters.fake import FakeSender, EchoResponder, InMemoryProcessedMessages
from app.adapters.postgres import PostgresProcessedMessages
from app.domain import InboundMessage
from app.schemas import FakeWebhook
from app.use_cases import HandleInboundMessage

from app.config import settings



app = FastAPI(title="Ramal")

handler = HandleInboundMessage(
    sender=FakeSender(), 
    responder=EchoResponder(), 
    processed=PostgresProcessedMessages(
        database_url=settings.database_url
    ))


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