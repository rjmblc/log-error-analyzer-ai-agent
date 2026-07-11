from fastapi import APIRouter,HTTPException
from pydantic import BaseModel
from typing import List
import logging
from src.services.log_analyzer_service import analyze_log

logger = logging.getLogger(__name__)

router = APIRouter()

class ChatMessage(BaseModel):
    role:str
    content:str

class ChatHistoryRequest(BaseModel):
    chat_history: List[ChatMessage]

@router.post("/chat/answer")
async def log_analyzer(request: ChatHistoryRequest):
    try:
        logger.info("Invoking analyze request call to process user question")
        chat_history = [msg.model_dump_json for msg in request.chat_history]
        result = analyze_log(chat_history)
        return result   
    
    except Exception as e:
        logger.error(f"Error in chat answer {e}",exc_info=True)
        raise HTTPException(status_code=500,detail=str(e))