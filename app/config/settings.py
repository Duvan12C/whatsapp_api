import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    MONGO_URI = os.getenv("MONGO_URI")
    MONGO_DB = os.getenv("MONGO_DB")
    GPT_TOKEN_IA = os.getenv("GPT_TOKEN_IA")
    DEEP_SEEK_TOKEN_IA = os.getenv("DEEP_SEEK_TOKEN_IA")
    BASE_URL_IA = os.getenv("BASE_URL_IA")
    GROQ_TOKEN_IA = os.getenv("GROQ_TOKEN_IA")


settings = Settings()
