from app.domain import InboundMessage
from app.ports import MessageSender, Responder



class HandleInboundMessage:
    def __init__(self, sender: MessageSender, responder: Responder):
        self.sender = sender
        self.responder = responder

    def execute(self, message: InboundMessage) -> None:
        answer = self.responder.reply(message)
        self.sender.send(to=message.sender, text=answer)
        