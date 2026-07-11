from fastapi import APIRouter,HTTPException

router = APIRouter()

@router.get("/health")
async def log_analyzer():
    return {"message":"Health Check Ok with response 200!"}