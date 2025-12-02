from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class Message(BaseModel):
    id: Optional[str] = None
    texto_mensaje: str
    numero_remitente: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    sentimiento: Optional[str] = None
    tema: Optional[str] = None
    resumen: Optional[str] = None
