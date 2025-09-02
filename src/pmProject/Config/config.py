import os 
from dotenv import load_dotenv

load_dotenv()

class Settings:
    APP_NAME: str = os.getenv("APP_NAME", "ProjetoAlysson")
    API_VERSION_01: str = os.getenv("API_VERSION_01", "/api/versioncontrol/1.0")
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./test.db")
    ENV: str = os.getenv("ENV", "dev")



settings = Settings()