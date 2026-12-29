from app.domain import InboundMessage
from app.ports import MessageSender, Responder, ProcessedMessages
from app.adapters.fake import InMemoryProcessedMessages



class HandleInboundMessage:
    def __init__(
            self, 
            sender: MessageSender, 
            responder: Responder,
            processed: ProcessedMessages):
        self.sender = sender
        self.responder = responder
        self.processed = processed

    def execute(self, message: InboundMessage) -> None:
        if not self.processed.register(message):
            print(f"Message {message.id} from {message.sender} already processed.")
            return
        answer = self.responder.reply(message)
        self.sender.send(to=message.sender, text=answer)


