from datetime import datetime

from fastapi import FastAPI
from contextlib import asynccontextmanager

from psycopg_pool import ConnectionPool
from langchain_openai import ChatOpenAI
from app.scheduling import TZ, Appointment
from app.adapters.fake import FakeSender, InMemoryCalendar
from app.adapters.agent import AgentResponder
from app.adapters.tools import build_tools
from app.adapters.postgres import PostgresConversationHistory, PostgresProcessedMessages
from app.domain import InboundMessage
from app.schemas import FakeWebhook
from app.use_cases import HandleInboundMessage

from app.config import settings

pool: ConnectionPool = ConnectionPool(
    settings.database_url, min_size=1, max_size=10, open=False
)

model = ChatOpenAI(
    model=settings.openai_model,
    api_key=settings.openai_api_key,
    timeout=20,
    max_retries=2,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    pool.open()
    yield
    pool.close()


app = FastAPI(title="Ramal", lifespan=lifespan)

calendar = InMemoryCalendar(
    appointments=[
        Appointment(
            start=datetime(2027, 1, 5, 10, 0, tzinfo=TZ),
            end=datetime(2027, 1, 5, 11, 0, tzinfo=TZ),
        )
    ],
)

handler = HandleInboundMessage(
    sender=FakeSender(),
    responder=AgentResponder(model, tools=build_tools(calendar)),
    processed=PostgresProcessedMessages(pool),
    history=PostgresConversationHistory(pool),
)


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
