# Backend WhatsApp Sentiment Analysis

Este proyecto es un backend desarrollado con **FastAPI** para procesar mensajes de WhatsApp, analizarlos con Inteligencia Artificial y guardar los resultados en **MongoDB**.

## 🚀 Tecnologías Usadas

*   **Python 3.10+**: Lenguaje principal.
*   **FastAPI**: Framework web moderno y de alto rendimiento para construir APIs.
*   **MongoDB**: Base de datos NoSQL para almacenar los mensajes y sus análisis.
*   **Pydantic**: Para la validación de datos y definición de modelos (DTOs).
*   **OpenAI SDK**: Cliente utilizado para conectar con el proveedor de IA.

## 🤖 Sobre la Inteligencia Artificial

Para el análisis de sentimientos, temas y resúmenes, se ha optado por utilizar el modelo **`openai/gpt-oss-120b`**.

> **¿Por qué este modelo?**
> Se evaluaron opciones como GPT-4 (OpenAI) y DeepSeek. Sin embargo, se eligió esta alternativa a través de un proveedor compatible con la API de OpenAI que es Groq, debido a que ofrece una **capa gratuita**, permitiendo realizar análisis complejos sin los altos costos asociados a los modelos propietarios de gama alta.

## 📂 Estructura del Proyecto

El proyecto sigue una arquitectura limpia y modular:

*   `app/routes`: Endpoints de la API (ej. Webhook de WhatsApp).
*   `app/services`: Lógica de negocio (conexión con IA, almacenamiento en DB).
*   `app/models`: Modelos de datos de base de datos (DTOs internos).
*   `app/schemas`: Esquemas de respuesta de la API (Standard Response).
*   `app/config`: Configuración del entorno y base de datos.

## 🛠️ Configuración e Instalación

### Requisitos Previos

- **Python 3.10+** instalado en tu sistema
- **MongoDB** instalado y corriendo localmente (o acceso a una instancia remota)
- **Git** para clonar el repositorio

### Pasos de Instalación

1.  **Clonar el repositorio**:
    ```bash
    git clone <url-del-repositorio>
    cd backend-whatsapp-sentiment
    ```
2.  **Crear entorno virtual**:
    
    Es recomendable usar un entorno virtual para aislar las dependencias del proyecto:
    
    ```bash
    # Crear el entorno virtual
    python -m venv venv
    ```

3.  **Activar el entorno virtual**:
    
    **En Windows:**
    ```bash
    venv\Scripts\activate
    ```
    
    **En Linux/Mac:**
    ```bash
    source venv/bin/activate
    ```
    
    > 💡 **Nota**: Deberías ver `(venv)` al inicio de tu línea de comandos, indicando que el entorno virtual está activo.
4.  **Instalar dependencias**:
    
    Con el entorno virtual activado, instala todas las dependencias necesarias:
    
    ```bash
    pip install -r requirements.txt
    ```
    
    Esto instalará:
    - `fastapi` - Framework web
    - `uvicorn` - Servidor ASGI
    - `pydantic` - Validación de datos
    - `pymongo` - Cliente de MongoDB
    - `python-dotenv` - Manejo de variables de entorno
    - `python-multipart` - Para manejo de formularios
    - `openai` - SDK para conectar con la API de IA
    - `dnspython` - Requerido para conexiones MongoDB
5.  **Configurar variables de entorno**:
    
    Crea un archivo `.env` en la raíz del proyecto con las siguientes variables:
    
    ```env
    # Configuración de MongoDB
    MONGO_URI=mongodb://localhost:27017
    MONGO_DB=whatsapp_sentiment
    
    # Configuración de IA (Groq)
    BASE_URL_IA=https://api.groq.com/openai/v1
    GROQ_TOKEN_IA=tu_api_key_de_groq_aqui
    ```
    
    > 🔑 **Importante**: Obtén tu API key gratuita de Groq en [https://console.groq.com](https://console.groq.com)

6.  **Verificar que MongoDB esté corriendo**:
    
    Asegúrate de que MongoDB esté activo en tu sistema. Puedes verificarlo con:
    
    ```bash
    # En Windows (si MongoDB está como servicio)
    net start MongoDB
    
    # En Linux/Mac
    sudo systemctl status mongod
    ```

## ▶️ Ejecución

Para levantar el servidor de desarrollo:

```bash
uvicorn app.main:app --reload
```

El servidor correrá en `http://127.0.0.1:8000`.

## 🌐 Configuración de ngrok para Desarrollo Local con Twilio

Cuando ejecutas la API localmente, Twilio **no puede** enviar mensajes directamente a `http://127.0.0.1:8000` porque esta dirección solo es accesible en tu computadora. Para recibir webhooks de WhatsApp en tu entorno local, necesitas usar **ngrok**, que crea un túnel público hacia tu servidor local.

### ¿Qué es ngrok?

ngrok es una herramienta que expone tu servidor local a Internet mediante una URL pública temporal. Esto permite que servicios externos como Twilio puedan enviar webhooks a tu API mientras desarrollas.

### Instalación de ngrok

1. **Descargar ngrok**:
   - Ve a [https://ngrok.com/download](https://ngrok.com/download)
   - Descarga la versión para tu sistema operativo
   - Extrae el archivo ejecutable

2. **Crear cuenta (opcional pero recomendado)**:
   - Regístrate en [https://dashboard.ngrok.com/signup](https://dashboard.ngrok.com/signup)
   - Obtén tu token de autenticación
   - Autentica ngrok (esto te permite sesiones más largas):
     ```bash
     ngrok authtoken TU_TOKEN_AQUI
     ```

### Uso de ngrok

1. **Inicia tu API local** (en una terminal):
   ```bash
   uvicorn app.main:app --reload
   ```
   
   Tu API estará corriendo en `http://127.0.0.1:8000`

2. **Inicia ngrok** (en otra terminal):
   ```bash
   ngrok http 8000
   ```

3. **Copia la URL pública** que ngrok te proporciona. Verás algo como:
   ```
   Forwarding    https://cce740b68c5e.ngrok-free.app -> http://localhost:8000
   ```
   
   La URL `https://cce740b68c5e.ngrok-free.app` es tu URL pública temporal.

### Configuración en Twilio

1. **Accede a la consola de Twilio**:
   - Ve a [https://console.twilio.com/](https://console.twilio.com/)
   - Navega a **Messaging** → **Try it out** → **Send a WhatsApp message**

2. **Configura el Sandbox de WhatsApp**:
   - En la sección **Sandbox Configuration**
   - En el campo **"When a message comes in"**, pega tu URL de ngrok seguida de `/webhook`:
     ```
     https://cce740b68c5e.ngrok-free.app/webhook
     ```
   - Selecciona el método **POST**
   - Haz clic en **Save**

3. **Prueba el webhook**:
   - Envía un mensaje de WhatsApp al número del sandbox de Twilio
   - Deberías ver la petición llegar a tu API local en los logs de uvicorn
   - También puedes ver las peticiones en la interfaz web de ngrok: `http://127.0.0.1:4040`

### 📝 Notas Importantes sobre ngrok

> ⚠️ **URL temporal**: La URL de ngrok cambia cada vez que reinicias ngrok (en la versión gratuita). Deberás actualizar la configuración en Twilio cada vez que reinicies ngrok.

> 💡 **Interfaz de inspección**: ngrok proporciona una interfaz web en `http://127.0.0.1:4040` donde puedes ver todas las peticiones HTTP que pasan por el túnel, muy útil para debugging.

> 🔒 **Seguridad**: No compartas tu URL de ngrok públicamente, ya que cualquiera con esa URL puede enviar peticiones a tu API local.

> 🚀 **Producción**: Para producción, deberás desplegar tu API en un servidor con una URL pública permanente (Heroku, Railway, AWS, etc.) y configurar esa URL en Twilio.

## 📡 Endpoints Principales

### `POST /webhook`
Recibe los mensajes de WhatsApp (Twilio o similar), los guarda y los analiza.

**Respuesta Exitosa:**
```json
{
  "status": "success",
  "message": "Mensaje procesado correctamente",
  "data": "OK"
}
```

**Respuesta de Error:**
```json
{
  "status": "error",
  "message": "Fallo en el análisis de IA",
  "data": null
}
```

### `GET /sentimientos`
Obtiene una lista de todos los sentimientos detectados en los mensajes.

**Descripción:**
Este endpoint devuelve un array con todos los sentimientos que la IA ha asignado a los mensajes guardados en la base de datos. Es útil para generar el **gráfico de pastel de sentimientos** en el dashboard.

**Ejemplo de uso:**
```bash
GET http://localhost:8000/sentimientos
```

**Respuesta Exitosa:**
```json
{
  "status": "success",
  "message": "Sentimientos obtenidos correctamente",
  "data": [
    "positivo",
    "positivo",
    "negativo",
    "neutral",
    "positivo",
    "negativo"
  ]
}
```

**Respuesta si no hay datos:**
```json
{
  "status": "error",
  "message": "No se encontraron sentimientos registrados",
  "data": null
}
```

### `GET /temas`
Obtiene una lista de todos los temas detectados en los mensajes.

**Descripción:**
Este endpoint devuelve un array con todos los temas que la IA ha asignado a los mensajes guardados en la base de datos. Es útil para generar el **gráfico de barras de temas** en el dashboard.

**Ejemplo de uso:**
```bash
GET http://localhost:8000/temas
```

**Respuesta Exitosa:**
```json
{
  "status": "success",
  "message": "Temas obtenidos correctamente",
  "data": [
    "Servicio al Cliente",
    "Calidad del Producto",
    "Servicio al Cliente",
    "Precio",
    "Limpieza",
    "Calidad del Producto"
  ]
}
```

**Respuesta si no hay datos:**
```json
{
  "status": "error",
  "message": "No se encontraron temas registrados",
  "data": null
}
```

### `GET /mensajes/recientes`
Obtiene el feed de mensajes recientes con su análisis de sentimiento y tema.

**Descripción:**
Este endpoint devuelve los últimos 50 mensajes recibidos, ordenados por timestamp descendente (más recientes primero). Cada mensaje incluye el análisis de IA con sentimiento, tema y resumen.

**Ejemplo de uso:**
```bash
GET http://localhost:8000/mensajes/recientes
```

**Respuesta Exitosa:**
```json
{
  "status": "success",
  "message": "Se obtuvieron 10 mensajes correctamente",
  "data": [
    {
      "id": "507f1f77bcf86cd799439011",
      "texto_mensaje": "Hola, me encanta su servicio!",
      "numero_remitente": "+1234567890",
      "timestamp": "2025-11-30T22:30:00",
      "sentimiento": "positivo",
      "tema": "Servicio al Cliente",
      "resumen": "Cliente satisfecho con el servicio"
    },
    {
      "id": "507f1f77bcf86cd799439012",
      "texto_mensaje": "El café estaba frío",
      "numero_remitente": "+0987654321",
      "timestamp": "2025-11-30T22:25:00",
      "sentimiento": "negativo",
      "tema": "Calidad del Producto",
      "resumen": "Cliente insatisfecho con la temperatura del café"
    }
  ]
}
```

## 📊 Endpoints Disponibles

Resumen de todos los endpoints de la API:

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/webhook` | Recibe mensajes de WhatsApp vía Twilio |
| GET | `/sentimientos` | Obtiene lista de todos los sentimientos |
| GET | `/temas` | Obtiene lista de todos los temas |
| GET | `/mensajes/recientes` | Feed de mensajes recientes con análisis completo |
