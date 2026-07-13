
from pydantic import BaseModel
from typing import List


class ChatMessage(BaseModel):
    role:str
    content:str

class ChatHistoryRequest(BaseModel):
    chat_history: List[ChatMessage]
