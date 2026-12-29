from pydantic import BaseModel


class FakeWebhook(BaseModel):
    message_id: str
    from_number: str
    body: str

