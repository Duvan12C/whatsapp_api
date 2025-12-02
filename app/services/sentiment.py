from bson import ObjectId
from app.config.mongodb import messages_collection
from app.logging_config import get_logger

logger = get_logger(__name__)


def get_sentiment():
    """
    Obtiene el sentimiento de todos los mensajes
    """
    try:
        logger.debug("Consultando sentimientos en MongoDB...")
        documents = messages_collection.find()

        resultado = messages_collection.aggregate(
            [{"$group": {"_id": "$sentimiento", "total": {"$sum": 1}}}]
        )

        sentiments_count = {doc["_id"]: doc["total"] for doc in resultado}

        logger.info(f"Sentimientos obtenidos: {sentiments_count}")
        return sentiments_count
    except Exception as e:
        logger.exception(f"Error al obtener sentimientos de MongoDB: {str(e)}")
        return None


def get_topic():
    """
    Obtiene el tema de todos los mensajes y su conteo
    """
    try:
        logger.debug("Consultando temas en MongoDB...")
        documents = messages_collection.find()

        resultado = messages_collection.aggregate(
            [{"$group": {"_id": "$tema", "total": {"$sum": 1}}}]
        )

        topics_count = {doc["_id"]: doc["total"] for doc in resultado}

        logger.info(f"Temas obtenidos: {topics_count}")
        return topics_count
    except Exception as e:
        logger.exception(f"Error al obtener temas de MongoDB: {str(e)}")
        return None
