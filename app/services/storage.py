from datetime import datetime
from bson import ObjectId
from app.config.mongodb import messages_collection
from app.models.message import Message
from app.logging_config import get_logger

logger = get_logger(__name__)


def save_message(body: str, sender: str):
    """
    Guarda el mensaje original que llega desde WhatsApp
    """
    try:
        logger.debug(f"Intentando guardar mensaje de {sender}")
        message = Message(texto_mensaje=body, numero_remitente=sender)

        doc = message.dict()

        result = messages_collection.insert_one(doc)
        logger.info(f"Mensaje guardado exitosamente con ID: {result.inserted_id}")
        return result.inserted_id
    except Exception as e:
        logger.exception(f"Error al guardar mensaje en MongoDB: {str(e)}")
        return None


def update_message_analysis(message_id, analysis: dict):
    """
    Actualiza el documento del mensaje con los resultados del análisis de IA
    """
    try:
        if not message_id:
            logger.warning("No se proporcionó message_id para actualizar")
            return

        logger.debug(f"Actualizando análisis para mensaje {message_id}")
        messages_collection.update_one(
            {"_id": ObjectId(message_id)}, {"$set": analysis}
        )
        logger.info(f"Análisis actualizado exitosamente para mensaje {message_id}")
    except Exception as e:
        logger.exception(
            f"Error al actualizar análisis en MongoDB para mensaje {message_id}: {str(e)}"
        )
