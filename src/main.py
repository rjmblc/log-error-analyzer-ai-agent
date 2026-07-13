from fastapi import FastAPI
from src.config.settings import Settings
from src.api.routes.log_analyzer_route import router as log_analyzer

settings = Settings()

app = FastAPI(title="Log Analyzer Agent")

app.include_router(log_analyzer)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "src.main:app",
        host = settings.API_HOST,
        port = settings.API_PORT,
    )