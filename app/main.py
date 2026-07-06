from fastapi import FastAPI

from app.database import Base, engine
from app.logger import logger
from app.routers.address import router as address_router

Base.metadata.create_all(bind=engine)

logger.info("Address Book API started successfully.")

app = FastAPI(
    title="Address Book API",
    version="1.0.0"
)

app.include_router(address_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Address Book API"
    }