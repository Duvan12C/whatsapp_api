from typing import List, Optional
from app.config.mongodb import messages_collection
from app.models.message import Message
from app.logging_config import get_logger

logger = get_logger(__name__)


def get_recent_messages(limit: int = 50) -> Optional[List[Message]]:
    """
    Obtiene los mensajes más recientes con su análisis de sentimiento y tema.

    Args:
        limit: Número máximo de mensajes a devolver (default: 50)

    Returns:
        Lista de mensajes ordenados por timestamp descendente, o None si hay error
    """
    try:
        logger.debug(f"Consultando últimos {limit} mensajes en MongoDB...")
        cursor = messages_collection.find().sort("timestamp", -1).limit(limit)

        messages = []
        for doc in cursor:
            msg_data = Message(
                id=str(doc["_id"]),
                texto_mensaje=doc.get("texto_mensaje", ""),
                numero_remitente=doc.get("numero_remitente", ""),
                timestamp=doc.get("timestamp"),
                sentimiento=doc.get("sentimiento"),
                tema=doc.get("tema"),
                resumen=doc.get("resumen"),
            )
            messages.append(msg_data)

        logger.info(f"Se obtuvieron {len(messages)} mensajes recientes de MongoDB")
        return messages
    except Exception as e:
        logger.exception(f"Error al obtener mensajes recientes de MongoDB: {str(e)}")
        return None
