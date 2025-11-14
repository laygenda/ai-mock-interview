from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """
    Membaca environment variables dari file .env
    """
    DATABASE_URL: str
    GEMINI_API_KEY: str

    class Config:
        env_file = ".env"

# Instance global yang akan diimpor oleh file lain
settings = Settings()