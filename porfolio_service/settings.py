from dotenv import load_dotenv
import os

load_dotenv()


class Settings:
    buda_api_url: str = os.getenv("BUDA_API_URL")

    class Config:
        env_file = ".env"


settings = Settings()
