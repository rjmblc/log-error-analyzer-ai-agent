from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    API_HOST:str = "localhost"
    API_PORT:int = 8000
    GROQ_API_KEY:str
    GROQ_MODEL_NAME:str="groq/llama-3.3-70b-versatile"
    GROQ_TEMPERATURE:float=0.2
    GEMINI_API_KEY:str
    GEMINI_MODEL_NAME:str    
    GEMINI_TEMPERATURE:float=0.2
    CHAT_ENDPOINT_URL:str
    
    class Config:
        env_file = ".env"
        extra = "ignore"
