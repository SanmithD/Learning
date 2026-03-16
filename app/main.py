from config.redisConfig import connectRedis
from config.mongoConfig import connectDB
from app.routes.chat import router as chat_router
from app.routes.ingest import router as ingest_router
from fastapi import FastAPI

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