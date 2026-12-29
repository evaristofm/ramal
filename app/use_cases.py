from app.domain import InboundMessage
from app.ports import MessageSender, Responder



class HandleInboundMessage:
    def __init__(self, sender: MessageSender, responder: Responder):
        self.sender = sender
        self.responder = responder
        self.list_of_id_messages = []

    def execute(self, message: InboundMessage) -> None:
        if message.id in self.list_of_id_messages:
            return
        self.list_of_id_messages.append(message.id)
        answer = self.responder.reply(message)
        self.sender.send(to=message.sender, text=answer)
        