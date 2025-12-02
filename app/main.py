from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.webhook import router as webhook_router
from app.routes.api import router as api_router
from app.logging_config import setup_logging, get_logger

# Configurar logging al inicio
setup_logging()
logger = get_logger(__name__)

app = FastAPI()

logger.info("Iniciando aplicación FastAPI - WhatsApp Sentiment Analysis")

# Configuración de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Vite dev server
        "http://127.0.0.1:5173",  # Alternativa con 127.0.0.1
    ],
    allow_credentials=True,
    allow_methods=["*"],  # Permite todos los métodos (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],  # Permite todos los headers
)

logger.info("CORS configurado correctamente")

app.include_router(webhook_router)
app.include_router(api_router, prefix="/api")

logger.info("Routers registrados: /webhook, /api/*")
