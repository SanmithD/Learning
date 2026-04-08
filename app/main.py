import time
import logging
from config.redisConfig import connectRedis
from config.mongoConfig import connectDB
from app.routes.chat import router as chat_router
from app.routes.ingest import router as ingest_router
from app.routes.agent import router as agent_router
from app.routes.react import router as react_router
from app.routes.ask import router as ask_router
from fastapi import FastAPI

logger = logging.getLogger("agent")

async def log_request(request, call_next):

    start = time.time()

    response = await call_next(request)

    duration = time.time() - start

    logger.info({
        "path": request.url.path,
        "method": request.method,
        "latency": duration
    })

    return response

app = FastAPI(title="Learning")

@app.on_event("startup")
def startup():
    connectRedis()
    connectDB()

@app.get('/')
def home():
    return {
        "message": "Hello world"
    }

app.include_router(chat_router)
app.include_router(ingest_router)
app.include_router(agent_router)
app.include_router(react_router)
app.include_router(ask_router)