from fastapi import APIRouter,HTTPException
import logging
from src.services.log_analyzer_service import analyze_log
from src.api.schemas.log_analyzer_schema import ChatHistoryRequest

logger = logging.getLogger(__name__)

#ChatHistoryRequestSettings = ChatHistoryRequest()

router = APIRouter()

@router.post("/chat/answer")
def log_analyzer(request: ChatHistoryRequest):
    try:
        logger.info("Invoking analyze request call to process user question")
        chat_history = [msg.model_dump()
                        for msg in request.chat_history]
        result = analyze_log(chat_history)
        return result   
    
    except Exception as e:
        logger.error(f"Error while processing the chat answer",exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Internal server error while analyzing log, {e}"
            )