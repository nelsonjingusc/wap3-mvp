from fastapi import FastAPI
from .routers import intents, settlements, health

app = FastAPI(
    title="WAP3 MVP Backend",
    description="MVP backend for intent, verification, and settlement workflows",
    version="0.1.0",
)


app.include_router(health.router, prefix="/health", tags=["health"])
app.include_router(intents.router, prefix="/intents", tags=["intents"])
app.include_router(settlements.router, prefix="/settlements", tags=["settlements"])
