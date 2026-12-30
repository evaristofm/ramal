from app.domain import ChatMessage, InboundMessage
from app.ports import ConversationHistory, MessageSender, ProcessedMessages, Responder
from app.adapters.fake import ChatMessage


class HandleInboundMessage:
    def __init__(
            self, 
            sender: MessageSender, 
            responder: Responder,
            processed: ProcessedMessages,
            history: ConversationHistory):
        self.sender = sender
        self.responder = responder
        self.processed = processed
        self.history = history

    def execute(self, message: InboundMessage) -> None:
        if not self.processed.register(message):
            print(f"Message {message.id} from {message.sender} already processed.")
            return
        
        self.history.add(
            channel=message.channel, 
            contact=message.sender, 
            message=ChatMessage(role="user", text=message.text))

        recent_history = self.history.recent(
            channel=message.channel, 
            contact=message.sender,
            limit=20)
        
        responder_reply = self.responder.reply(recent_history)
        
        self.sender.send(to=message.sender, text=responder_reply)

        self.history.add(
            channel=message.channel,
            contact=message.sender,
            message=ChatMessage(role="assistant", text=responder_reply),
        )


