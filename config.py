from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    mongo_uri: str = "mongodb://127.0.0.1:27017"
    database_name: str = "quiz_generator"
    gemini_api_key: Optional[str] = None
    groq_api_key: Optional[str] = None
    
    class Config:
        env_file = ".env"

settings = Settings()

