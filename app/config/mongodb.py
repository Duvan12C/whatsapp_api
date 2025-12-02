from pymongo import MongoClient
from app.config.settings import settings

client = MongoClient(settings.MONGO_URI)

db = client[settings.MONGO_DB]

messages_collection = db["messages"]
